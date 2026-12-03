from __future__ import annotations

import json
import math
import random
import re
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk


WORD_RE = re.compile(r"[a-z0-9]+", re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D\u20E3]")
PUNCTUATION = {".", ",", "!", "?", ";", ":"}
PAD_TOKEN = "<pad:>"
END_TOKEN = "<end:>"
SPECIAL_TOKENS = {"<user:>", "<answer:>", PAD_TOKEN, "<unk>"}


def readable_text(tokens: list[str]) -> str:
    """Convert the corpus' space-separated punctuation to normal display text."""
    text = " ".join(tokens).strip()
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)
    text = re.sub(r"([([{])\s+", r"\1", text)
    text = re.sub(r"\s+([)\]}])", r"\1", text)
    return text


def load_corpus(path: str | Path | None = None) -> list[str]:
    """Load one JSON string per line from corpus.jsonl beside this script."""
    corpus_path = Path(path) if path is not None else Path(__file__).with_name("corpus.jsonl")
    if not corpus_path.is_file():
        raise FileNotFoundError(
            f"Corpus file not found: {corpus_path}. "
            "Place corpus.jsonl beside pip_tlm.py."
        )

    corpus: list[str] = []
    with corpus_path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            if not raw_line.strip():
                continue
            try:
                item = json.loads(raw_line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON in {corpus_path.name} at line {line_number}: {exc}"
                ) from exc
            if not isinstance(item, str):
                raise ValueError(
                    f"{corpus_path.name} line {line_number} must be a JSON string."
                )
            item = item.strip()
            if item:
                corpus.append(item)

    if not corpus:
        raise ValueError(f"No training examples found in {corpus_path}.")
    return corpus



class PipTLM:
    """A tiny trainable word model with corpus matching to avoid bad repeat loops."""

    def __init__(
        self,
        corpus: list[str] | None = None,
        hidden_size: int = 24,
        context_size: int = 10,
        learning_rate: float = 0.03,
        seed: int | None = None,
    ) -> None:
        self.corpus = list(load_corpus() if corpus is None else corpus)
        self.hidden_size = hidden_size
        self.context_size = context_size
        self.learning_rate = learning_rate
        self.rng = random.Random(seed)
        self.training_step = 0
        self.pair_position = 0
        self.last_probability = 0.0
        self.last_loss = 0.0
        self.generated_text = ""
        self.last_response_source = "corpus example"
        self.vocab: list[str] = []
        self.word_lookup: dict[str, int] = {}
        self.pairs: list[tuple[tuple[int, ...], int]] = []
        self.examples: list[tuple[str, str]] = []
        self.w1: list[list[float]] = []
        self.w2: list[list[float]] = []
        self.bias_hidden: list[float] = []
        self.bias_output: list[float] = []
        self._build_examples()
        self.answer_bigrams: set[tuple[str, str]] = set()
        for _, answer in self.examples:
            answer_words = self._normal_words(answer)
            self.answer_bigrams.update(zip(answer_words, answer_words[1:]))
        self.rebuild_vocabulary()
        self.build_training_pairs()
        self.initialize_network()
        self.generate_sentence()

    def _build_examples(self) -> None:
        self.examples = []
        for line in self.corpus:
            if "<user:>" not in line or "<answer:>" not in line:
                continue
            # rpartition supports the corpus example that asks what <answer:> means.
            before, marker, answer = line.rpartition("<answer:>")
            if not marker:
                continue
            question = before.split("<user:>", 1)[1].strip()
            self.examples.append((question, answer.strip()))

    def rebuild_vocabulary(self) -> None:
        self.vocab = []
        self.word_lookup = {}
        self.vocab = [PAD_TOKEN]
        self.word_lookup = {PAD_TOKEN: 0}
        for line in self.corpus:
            line = line if line.endswith(END_TOKEN) else line + " " + END_TOKEN
            for word in line.split(" "):
                if word not in self.word_lookup:
                    self.word_lookup[word] = len(self.vocab)
                    self.vocab.append(word)
        self.unknown_id = self.word_lookup.get("<unk>", 0)

    def word_index(self, word: str) -> int:
        return self.word_lookup.get(word, self.unknown_id)

    def build_training_pairs(self) -> None:
        self.pairs = []
        for line in self.corpus:
            line = line if line.endswith(END_TOKEN) else line + " " + END_TOKEN
            words = line.split(" ")
            for position in range(self.context_size, len(words)):
                context_words = words[position - self.context_size:position]
                context = tuple(self.word_index(word) for word in context_words)
                target = self.word_index(words[position])
                self.pairs.append((context, target))
        self.pair_position = 0 if not self.pairs else self.pair_position % len(self.pairs)

    def initialize_network(self) -> None:
        vocab_size = len(self.vocab)
        self.w1 = [[self.rng.uniform(-0.1, 0.1) for _ in range(self.hidden_size)] for _ in range(vocab_size)]
        self.w2 = [[self.rng.uniform(-0.1, 0.1) for _ in range(vocab_size)] for _ in range(self.hidden_size)]
        self.bias_hidden = [0.0] * self.hidden_size
        self.bias_output = [0.0] * vocab_size
        self.last_loss = 0.0
        self.last_probability = 0.0

    def forward(self, context: tuple[int, ...]) -> tuple[list[float], list[float]]:
        hidden: list[float] = []
        for h in range(self.hidden_size):
            total = self.bias_hidden[h]
            for token_id in context:
                total += self.w1[token_id][h]
            hidden.append(math.tanh(total))

        logits: list[float] = []
        for token_id in range(len(self.vocab)):
            total = self.bias_output[token_id]
            for h in range(self.hidden_size):
                total += hidden[h] * self.w2[h][token_id]
            logits.append(total)

        max_logit = max(logits) if logits else 0.0
        exp_values = [math.exp(max(-60.0, value - max_logit)) for value in logits]
        denominator = sum(exp_values) or 1.0
        probabilities = [value / denominator for value in exp_values]
        return hidden, probabilities

    def train_one(self) -> None:
        if not self.pairs:
            return
        if not 0 <= self.pair_position < len(self.pairs):
            self.pair_position = 0
        context, target = self.pairs[self.pair_position]
        hidden, probabilities = self.forward(context)
        probability = max(probabilities[target], 1e-12)
        self.last_probability = probability
        self.last_loss = -math.log(probability)

        d_output = probabilities[:]
        d_output[target] -= 1.0

        # Calculate hidden gradients before changing output weights.
        d_hidden = [0.0] * self.hidden_size
        for h in range(self.hidden_size):
            gradient = 0.0
            row = self.w2[h]
            for token_id, output_gradient in enumerate(d_output):
                gradient += output_gradient * row[token_id]
            d_hidden[h] = gradient * (1.0 - hidden[h] * hidden[h])

        lr = self.learning_rate
        for h in range(self.hidden_size):
            row = self.w2[h]
            hidden_value = hidden[h]
            for token_id, output_gradient in enumerate(d_output):
                row[token_id] -= lr * output_gradient * hidden_value
        for token_id, gradient in enumerate(d_output):
            self.bias_output[token_id] -= lr * gradient

        # Update each context embedding, matching the original model's layout.
        for token_id in context:
            embedding = self.w1[token_id]
            for h in range(self.hidden_size):
                embedding[h] -= lr * d_hidden[h]
        for h, gradient in enumerate(d_hidden):
            self.bias_hidden[h] -= lr * gradient

        self.training_step += 1
        self.pair_position = (self.pair_position + 1) % len(self.pairs)

    @staticmethod
    def _normal_words(text: str) -> list[str]:
        return [word.casefold() for word in WORD_RE.findall(text)]

    def _emoji_style(self, text: str, question: str = "") -> str:
        # Preserve emoji when someone explicitly asks for them. Otherwise, since
        # most original examples contain emojis, omit them from most replies.
        if "emoji" in question.casefold() or self.rng.random() < 0.25:
            return text
        text = EMOJI_RE.sub("", text)
        return re.sub(r"\s{2,}", " ", text).strip()

    def find_corpus_answer(self, question: str, threshold: float = 0.84) -> str | None:
        query_words = self._normal_words(question)
        if not query_words:
            return None
        query_set = set(query_words)
        best_score = 0.0
        best_answer: str | None = None

        for known_question, answer in self.examples:
            known_words = self._normal_words(known_question)
            if not known_words:
                continue
            known_set = set(known_words)
            overlap = len(query_set & known_set)
            if not overlap:
                continue
            precision = overlap / len(query_set)
            recall = overlap / len(known_set)
            score = 2.0 * precision * recall / (precision + recall)
            if score > best_score:
                best_score = score
                best_answer = answer

        if best_score >= threshold:
            return best_answer
        return None

    def best_word(self, context: tuple[int, ...], recent: list[str]) -> int:
        _, probabilities = self.forward(context)
        best_index = self.unknown_id
        best_score = -1.0
        previous = recent[-1] if recent else ""
        recent_set = set(recent[-4:])

        for token_id, probability in enumerate(probabilities):
            token = self.vocab[token_id]
            if token in SPECIAL_TOKENS:
                continue
            if token == previous:
                continue
            score = probability
            if token in recent_set:
                score *= 0.18
            if token in PUNCTUATION and previous in PUNCTUATION:
                score *= 0.01
            words_already_generated = sum(1 for item in recent if WORD_RE.search(item))
            if token in PUNCTUATION and words_already_generated < 3:
                continue
            # Emojis remain supported, but the model should not attach one to every answer.
            if any(ord(char) > 0x1F000 for char in token):
                score *= 0.20
            if score > best_score:
                best_score = score
                best_index = token_id
        return best_index

    def _looks_repetitive_or_broken(self, tokens: list[str]) -> bool:
        if not tokens:
            return True
        if any(token in SPECIAL_TOKENS for token in tokens):
            return True
        if any(tokens[i] == tokens[i - 1] == tokens[i - 2] for i in range(2, len(tokens))):
            return True
        if any(tokens[i] in PUNCTUATION and tokens[i - 1] in PUNCTUATION for i in range(1, len(tokens))):
            return True
        words = [token.casefold() for token in tokens if WORD_RE.search(token)]
        if len(words) < 3:
            return True
        if len(words) >= 5 and len(set(words)) / len(words) < 0.55:
            return True
        bigrams = list(zip(words, words[1:]))
        if len(bigrams) >= 4 and len(set(bigrams)) / len(bigrams) < 0.65:
            return True
        # A tiny model can emit unrelated vocabulary words that are not repeated.
        # Reject text whose word pairs hardly ever occur in the corpus' answers.
        if len(bigrams) >= 2:
            grounded = sum(1 for pair in bigrams if pair in self.answer_bigrams)
            if grounded / len(bigrams) < 0.45:
                return True
        return False

    def generate_neural_answer(self, question: str, token_count: int = 16) -> str:
        seed_words = ["<user:>"] + question.strip().split() + ["<answer:>"]
        seed_words = seed_words[-self.context_size:]
        while len(seed_words) < self.context_size:
            seed_words.insert(0, "<user:>")
        context = [self.word_index(word) for word in seed_words]
        recent: list[str] = []

        for _ in range(token_count):
            next_id = self.best_word(tuple(context), recent)
            token = self.vocab[next_id]
            if token in {"<user:>", "<answer:>", END_TOKEN, PAD_TOKEN, "<unk>"}:
                break
            # Allow an occasional emoji, rather than forcing one into every response.
            if any(ord(char) > 0x1F000 for char in token) and self.rng.random() > 0.10:
                recent.append(token)
                context = context[1:] + [next_id]
                continue
            recent.append(token)
            context = context[1:] + [next_id]
            if token in {".", "!", "?"} and len([t for t in recent if WORD_RE.search(t)]) >= 4:
                break

        if self._looks_repetitive_or_broken(recent):
            self.last_response_source = "safe fallback (model output was repetitive)"
            return "I do not have a reliable answer for that question yet."
        self.last_response_source = "neural model"
        return readable_text(recent)

    def answer_question(self, question: str) -> str:
        question = question.strip()
        if not question:
            self.last_response_source = "empty input"
            return "Please enter a question first."

        matched_answer = self.find_corpus_answer(question)
        if matched_answer is not None:
            self.last_response_source = "matching corpus example"
            # Remove accidental repeated markers if a marker was discussed in the example.
            cleaned = matched_answer.replace("<user:>", "user token").replace("<answer:>", "answer token")
            return self._emoji_style(cleaned.strip(), question)

        return self.generate_neural_answer(question)

    def generate_sentence(self) -> str:
        """Display a rotating corpus question/answer example, not a random token loop."""
        if not self.examples:
            self.generated_text = "No training examples are available."
            return self.generated_text
        index = (self.training_step // 40) % len(self.examples)
        question, answer = self.examples[index]
        answer = self._emoji_style(answer, question)
        self.generated_text = "Question: " + question + "\nPip: " + answer
        self.last_response_source = "corpus example"
        return self.generated_text

    def state_dict(self) -> dict[str, object]:
        return {
            "format": "Pip TLM save",
            "version": 3,
            "hidden_size": self.hidden_size,
            "context_size": self.context_size,
            "learning_rate": self.learning_rate,
            "w1": self.w1,
            "w2": self.w2,
            "bias_hidden": self.bias_hidden,
            "bias_output": self.bias_output,
            "vocab": self.vocab,
            "training_step": self.training_step,
            "pair_position": self.pair_position,
            "generated_text": self.generated_text,
        }

    def load_state_dict(self, state: dict[str, object]) -> None:
        if int(state.get("hidden_size", self.hidden_size)) != self.hidden_size or int(state.get("context_size", self.context_size)) != self.context_size:
            raise ValueError("This save uses different model dimensions.")
        if state.get("vocab") != self.vocab:
            raise ValueError("This save uses a different vocabulary. Use the same corpus version as the save.")

        vocab_size = len(self.vocab)
        w1 = state.get("w1")
        w2 = state.get("w2")
        bias_hidden = state.get("bias_hidden")
        bias_output = state.get("bias_output")
        if not isinstance(w1, list) or len(w1) != vocab_size:
            raise ValueError("The save's input weights have the wrong size.")
        if not isinstance(w2, list) or len(w2) != self.hidden_size:
            raise ValueError("The save's output weights have the wrong size.")
        if not isinstance(bias_hidden, list) or len(bias_hidden) != self.hidden_size:
            raise ValueError("The save's hidden biases have the wrong size.")
        if not isinstance(bias_output, list) or len(bias_output) != vocab_size:
            raise ValueError("The save's output biases have the wrong size.")

        new_w1 = [[float(value) for value in row] for row in w1]
        new_w2 = [[float(value) for value in row] for row in w2]
        if any(len(row) != self.hidden_size for row in new_w1) or any(len(row) != vocab_size for row in new_w2):
            raise ValueError("The save contains malformed weight arrays.")

        self.w1 = new_w1
        self.w2 = new_w2
        self.bias_hidden = [float(value) for value in bias_hidden]
        self.bias_output = [float(value) for value in bias_output]
        self.training_step = max(0, int(state.get("training_step", 0)))
        self.pair_position = int(state.get("pair_position", 0))
        if not self.pairs or not 0 <= self.pair_position < len(self.pairs):
            self.pair_position = 0
        self.generated_text = str(state.get("generated_text", ""))


class PipTLMApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Pip TLM — Tiny Language Model")
        self.root.geometry("880x650")
        self.root.minsize(650, 500)
        self.root.configure(bg="#785000")

        self.model = PipTLM()
        self.running = True
        self.refresh_counter = 0
        self.custom_answer_is_showing = False

        tk.Label(root, text="🐀 Pip TLM", bg="#785000", fg="#fff4d2", font=("Helvetica", 24, "bold")).pack(anchor="w", padx=20, pady=(16, 0))
        tk.Label(root, text="Tiny Language Model  •  ten-token context  •  emojis are optional", bg="#785000", fg="#f5dfaa", font=("Helvetica", 10)).pack(anchor="w", padx=22, pady=(2, 12))

        ask_row = tk.Frame(root, bg="#785000")
        ask_row.pack(fill="x", padx=20, pady=(0, 10))
        self.prompt_entry = ttk.Entry(ask_row, font=("Helvetica", 12))
        self.prompt_entry.pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 8))
        self.prompt_entry.bind("<Return>", self.ask_pip_event)
        ttk.Button(ask_row, text="Ask Pip", command=self.ask_pip).pack(side="left")

        controls = tk.Frame(root, bg="#785000")
        controls.pack(fill="x", padx=20, pady=(0, 12))
        self.pause_button = ttk.Button(controls, text="Pause Training", command=self.toggle_training)
        self.pause_button.pack(side="left", padx=(0, 6))
        ttk.Button(controls, text="Generate Example", command=self.generate_example).pack(side="left", padx=6)
        ttk.Button(controls, text="Save", command=self.save_model).pack(side="left", padx=6)
        ttk.Button(controls, text="Load", command=self.load_model).pack(side="left", padx=6)
        ttk.Button(controls, text="Reset Model", command=self.reset_model).pack(side="left", padx=6)

        panel = tk.Frame(root, bg="#24190c", highlightthickness=1, highlightbackground="#c79b4b")
        panel.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.status_label = tk.Label(panel, text="TRAINING", bg="#24190c", fg="#a7e5a1", font=("Helvetica", 11, "bold"))
        self.status_label.pack(anchor="w", padx=16, pady=(14, 3))
        self.metrics_label = tk.Label(panel, text="", bg="#24190c", fg="#f4e8ce", font=("Menlo", 10), justify="left", anchor="w")
        self.metrics_label.pack(fill="x", padx=16, pady=(0, 14))
        tk.Label(panel, text="Pip's response / corpus example", bg="#24190c", fg="#f7c96a", font=("Helvetica", 12, "bold")).pack(anchor="w", padx=16, pady=(0, 6))
        self.output = tk.Text(panel, height=10, wrap="word", bg="#100d08", fg="#f8edda", insertbackground="white", relief="flat", font=("Menlo", 12), padx=12, pady=10)
        self.output.pack(fill="both", expand=True, padx=16, pady=(0, 8))
        self.output.configure(state="disabled")
        self.source_label = tk.Label(panel, text="Response source: corpus example", bg="#24190c", fg="#bbaa8d", font=("Helvetica", 9))
        self.source_label.pack(anchor="w", padx=16, pady=(0, 12))

        self.update_output()
        self.refresh_metrics()
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.after(20, self.tick)

    def update_output(self) -> None:
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", self.model.generated_text)
        self.output.configure(state="disabled")
        self.source_label.configure(text="Response source: " + self.model.last_response_source)

    def refresh_metrics(self) -> None:
        self.status_label.configure(text="TRAINING" if self.running else "PAUSED", fg="#a7e5a1" if self.running else "#f7c96a")
        metrics = (
            f"Vocabulary: {len(self.model.vocab)}     Training pairs: {len(self.model.pairs)}\n"
            f"Training step: {self.model.training_step:,}     Loss: {self.model.last_loss:.4f}\n"
            f"Learning rate: {self.model.learning_rate:g}     Hidden units: {self.model.hidden_size}"
        )
        self.metrics_label.configure(text=metrics)
        self.pause_button.configure(text="Pause Training" if self.running else "Resume Training")

    def tick(self) -> None:
        if self.running:
            self.model.train_one()
            if self.model.training_step > 0 and self.model.training_step % 40 == 0 and not self.custom_answer_is_showing:
                self.model.generate_sentence()
                self.update_output()
        self.refresh_counter += 1
        if self.refresh_counter >= 4:
            self.refresh_counter = 0
            self.refresh_metrics()
        self.root.after(20, self.tick)

    def ask_pip_event(self, _event: tk.Event) -> None:
        self.ask_pip()

    def ask_pip(self) -> None:
        question = self.prompt_entry.get().strip()
        if not question:
            return
        answer = self.model.answer_question(question)
        self.model.generated_text = "You: " + question + "\nPip: " + answer
        self.custom_answer_is_showing = True
        self.prompt_entry.delete(0, "end")
        self.update_output()
        self.refresh_metrics()

    def generate_example(self) -> None:
        self.custom_answer_is_showing = False
        self.model.generate_sentence()
        self.update_output()
        self.refresh_metrics()

    def toggle_training(self) -> None:
        self.running = not self.running
        self.refresh_metrics()

    def reset_model(self) -> None:
        confirmed = messagebox.askyesno("Reset Pip TLM", "Reset the model weights and training step? Save the model first if you want to keep its progress.")
        if not confirmed:
            return
        self.model = PipTLM()
        self.running = True
        self.custom_answer_is_showing = False
        self.update_output()
        self.refresh_metrics()

    def save_model(self) -> None:
        filename = filedialog.asksaveasfilename(title="Save Pip TLM", defaultextension=".json", filetypes=[("Pip TLM save", "*.json"), ("All files", "*.*")])
        if not filename:
            return
        try:
            Path(filename).write_text(json.dumps(self.model.state_dict(), ensure_ascii=False), encoding="utf-8")
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc))
            return
        messagebox.showinfo("Pip TLM", "Model weights and training state saved.")

    def load_model(self) -> None:
        filename = filedialog.askopenfilename(title="Load Pip TLM", filetypes=[("Pip TLM save", "*.json"), ("All files", "*.*")])
        if not filename:
            return
        try:
            state = json.loads(Path(filename).read_text(encoding="utf-8"))
            if not isinstance(state, dict):
                raise ValueError("The save must contain a JSON object.")
            self.model.load_state_dict(state)
        except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
            messagebox.showerror("Load failed", str(exc))
            return
        self.custom_answer_is_showing = True
        self.update_output()
        self.refresh_metrics()
        messagebox.showinfo("Pip TLM", "Model loaded.")

    def close(self) -> None:
        self.running = False
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    PipTLMApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
