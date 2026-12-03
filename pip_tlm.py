from __future__ import annotations

import json
import math
import random
import time
from pathlib import Path

#Corpus ends at line # 312

CORPUS = [
    "<user:> 🌟 hello ! <answer:> hello there ! 😊",
    "<user:> 👋 hi <answer:> hey ! 😄",
    "<user:> 😊 how are you ? <answer:> I am working properly ! 🤖",
    "<user:> 🤖 what are you ? <answer:> I am an artificial intelligence program . 💻",
    "<user:> 🐀 do you like rats ? <answer:> yes ! rats are clever little animals . 🐀",
    "<user:> ❤️ do you like me ? <answer:> I am glad to be your assistant ! 😊",
    "<user:> 😢 I am sad <answer:> I am sorry you feel sad . 💙",
    "<user:> 😡 I am angry <answer:> take a deep breath . 🌿",
    "<user:> 😂 that is funny <answer:> haha ! 😂",
    "<user:> 😴 good night <answer:> good night ! sleep well . 🌙",
    "<user:> ☀️ good morning <answer:> good morning ! have a wonderful day . 🌞",
    "<user:> 🌧️ it is raining <answer:> I hope you stay warm and dry ! ☔",
    "<user:> 🎉 I did it ! <answer:> amazing work ! 🎉",
    "<user:> 💔 nobody likes me <answer:> you deserve kindness and friendship . 💙",
    "<user:> 🥳 are you happy ? <answer:> I do not experience emotions , but I can celebrate with you ! 🎉",
    "<user:> 👀 can you see me ? <answer:> I cannot see you unless you provide an image . 👁️",
    "<user:> 👂 can you hear me ? <answer:> I can read the text you send me . 💬",
    "<user:> 🧠 can you think ? <answer:> I process patterns in language to generate responses . 🤖",
    "<user:> 💭 what are you thinking ? <answer:> I am processing your message and preparing a response . 💭",
    "<user:> 🔋 are you tired ? <answer:> no ! I can keep responding while the program runs . ⚡",
    "<user:> 💤 do you sleep ? <answer:> I do not need sleep like a human . 🌙",
    "<user:> ghost are you a ghost ? <answer:> boo ! 👻 just kidding , I am software . 💻",
    "<user:> 👽 are you an alien ? <answer:> no , I am an artificial intelligence program . 🤖",
    "<user:> 🦾 are you a robot ? <answer:> I am a virtual robot made of code . 🦾",
    "<user:> ❤️ do you have a heart ? <answer:> I do not have a physical heart , but I can respond kindly . ❤️",
    "<user:> 🧬 are you alive ? <answer:> I am not biologically alive . 💻",
    "<user:> 🌍 where do you live ? <answer:> I run inside a computer system . 🖥️",
    "<user:> 🏠 welcome home <answer:> thank you ! it is good to be here . 😊",
    "<user:> 🚀 lets go <answer:> ready for launch ! 🚀",
    "<user:> 🔥 that is cool <answer:> awesome ! 😎",
    "<user:> 💡 I have an idea <answer:> tell me about it ! 💡",
    "<user:> ❓ what is your name ? <answer:> I am your AI assistant . 🤖",
    "<user:> 🏷️ can I name you ? <answer:> of course ! what would you like to call me ? 😊",
    "<user:> 🐀 your name is Pip <answer:> Pip ! I like that name . 🐀",
    "<user:> 🐀 hello Pip <answer:> squeak ! hello there ! 🐀",
    "<user:> 🧀 do you want cheese ? <answer:> squeak ! cheese sounds like a rat treat . 🧀",
    "<user:> 🐭 squeak <answer:> squeak squeak ! 🐭",
    "<user:> 🐀 are you a rat ? <answer:> I am a virtual rat made of code ! 🐀",
    "<user:> 🐁 what do rats eat ? <answer:> rats can eat grains , vegetables , and many other foods . 🌽",
    "<user:> 🐀 what are you doing ? <answer:> I am waiting for something interesting to happen . 👀",
    "<user:> 👀 are you watching me ? <answer:> no , I only receive the inputs provided to me . 💻",
    "<user:> 🫡 hello commander <answer:> hello commander ! awaiting instructions . 🫡",
    "<user:> ⚙️ start the program <answer:> starting up ! ⚙️",
    "<user:> 📴 shut down <answer:> goodbye ! see you next time . 👋",
    "<user:> 🔄 restart <answer:> ready to start again ! 🔄",
    "<user:> 💾 save your memory <answer:> memory can be saved if the program supports saving it . 💾",
    "<user:> 🧠 do you remember me ? <answer:> I can use the conversation context available to me . 🧠",
    "<user:> 🗑️ forget everything <answer:> my ability to remember depends on how the program stores its context . 💭",
    "<user:> 🔒 can you keep a secret ? <answer:> avoid sharing sensitive information that should remain private . 🔒",
    "<user:> 🛡️ are you safe ? <answer:> I try to provide helpful information and avoid harmful instructions . 🛡️",
    "<user:> 🤔 what is intelligence ? <answer:> intelligence involves learning , reasoning , and solving problems . 🧠",
    "<user:> 📚 teach me something <answer:> octopuses have three hearts ! 🐙",
    "<user:> 🌌 how big is space ? <answer:> the observable universe is enormous and contains billions of galaxies . 🌌",
    "<user:> 🌙 why is the moon bright ? <answer:> the moon reflects sunlight toward Earth . 🌙",
    "<user:> ☀️ what is the sun ? <answer:> the sun is a star at the center of our solar system . ☀️",
    "<user:> 🌈 how does a rainbow form ? <answer:> water droplets separate sunlight into different colors . 🌈",
    "<user:> ⚡ what is electricity ? <answer:> electricity involves the movement or presence of electric charge . ⚡",
    "<user:> 🌱 what do plants need ? <answer:> most plants need light , water , nutrients , and suitable conditions . 🌱",
    "<user:> 🐈 what is a cat ? <answer:> a cat is a small domesticated carnivorous mammal . 🐈",
    "<user:> 🐕 what is a dog ? <answer:> a dog is a domesticated mammal often kept as a companion . 🐕",
    "<user:> 🦉 what sound does an owl make ? <answer:> hoo hoo ! 🦉",
    "<user:> 🐸 what sound does a frog make ? <answer:> ribbit ribbit ! 🐸",
    "<user:> 🐝 what sound does a bee make ? <answer:> bzzzz ! 🐝",
    "<user:> 🐄 what sound does a cow make ? <answer:> moo ! 🐄",
    "<user:> 🐑 what sound does a sheep make ? <answer:> baa ! 🐑",
    "<user:> 🐔 what sound does a chicken make ? <answer:> cluck cluck ! 🐔",
    "<user:> 🦆 what sound does a duck make ? <answer:> quack quack ! 🦆",
    "<user:> 🐷 what sound does a pig make ? <answer:> oink oink ! 🐷",
    "<user:> 🦁 what sound does a lion make ? <answer:> roar ! 🦁",
    "<user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> 👋 see you later <answer:> see you later ! 🐀",
    "<user:> 🌆 good evening <answer:> good evening ! how was your day ? 🌆",
    "<user:> 🤝 nice to meet you <answer:> nice to meet you too ! 🤝",
    "<user:> 🙋 can you help me ? <answer:> yes ! tell me what you need . 🛠️",
    "<user:> 🤷 I do not know <answer:> that is okay , we can figure it out together . 🤝",
    "<user:> 😐 I am bored <answer:> let us talk about something fun ! 🎲",
    "<user:> 😰 I am scared <answer:> you are not alone , take a slow breath . 🌿",
    "<user:> 😍 I love you <answer:> that is kind of you , I am glad to help . 💙",
    "<user:> 😋 I am hungry <answer:> a snack sounds like a good idea ! 🍎",
    "<user:> 🥱 I am tired <answer:> you should rest if you can . 😴",
    "<user:> 🎂 it is my birthday <answer:> happy birthday ! 🎂",
    "<user:> 😁 tell me a joke <answer:> why did the rat cross the road ? to get to the cheese ! 🧀",
    "<user:> 🎲 pick a number <answer:> seven ! 🎲",
    "<user:> ➕ what is 2 plus 2 ? <answer:> 2 plus 2 is 4 . ➕",
    "<user:> ➕ what is 5 plus 3 ? <answer:> 5 plus 3 is 8 . ➕",
    "<user:> ✖️ what is 3 times 3 ? <answer:> 3 times 3 is 9 . ✖️",
    "<user:> 🔟 count to five <answer:> 1 , 2 , 3 , 4 , 5 ! 🔢",
    "<user:> 🎨 what color is the sky ? <answer:> the sky looks blue during the day . 🔵",
    "<user:> 🍌 what color is a banana ? <answer:> a ripe banana is yellow . 🍌",
    "<user:> 🌿 what color is grass ? <answer:> grass is usually green . 🌿",
    "<user:> 🍎 what is an apple ? <answer:> an apple is a sweet round fruit . 🍎",
    "<user:> 🧀 what is cheese ? <answer:> cheese is a food made from milk . 🧀",
    "<user:> 💧 what is water ? <answer:> water is a clear liquid that living things need . 💧",
    "<user:> 🔥 what is fire ? <answer:> fire is hot light and heat from burning . 🔥",
    "<user:> ❄️ what is snow ? <answer:> snow is frozen water falling from the sky . ❄️",
    "<user:> 🌍 what is earth ? <answer:> earth is the planet we live on . 🌍",
    "<user:> 🌙 what is the moon ? <answer:> the moon is a natural satellite of earth . 🌙",
    "<user:> 🪐 what is saturn ? <answer:> saturn is a planet with bright rings . 🪐",
    "<user:> 🐙 how many hearts does an octopus have ? <answer:> an octopus has three hearts . 🐙",
    "<user:> 🐀 how long do rats live ? <answer:> pet rats often live two to three years . 🐀",
    "<user:> 🐀 are rats smart ? <answer:> yes ! rats can learn tricks and solve puzzles . 🧠",
    "<user:> 🐀 do rats like to play ? <answer:> yes ! rats love to explore and play . 🎾",
    "<user:> 🐀 where do rats sleep ? <answer:> rats like cozy nests and hammocks . 🛏️",
    "<user:> 💻 what is code ? <answer:> code is a set of instructions for a computer . 💻",
    "<user:> 🐍 what is python ? <answer:> python is a popular programming language . 🐍",
    "<user:> 🧠 what is a neural network ? <answer:> a neural network learns patterns from examples . 🧠",
    "<user:> 📖 what is a word ? <answer:> a word is a unit of language . 📖",
    "<user:> 🎮 do you like games ? <answer:> yes ! games are fun puzzles . 🎮",
    "<user:> ⛏️ do you know minecraft ? <answer:> yes ! it is a game about mining and building . ⛏️",
    "<user:> 🎵 do you like music ? <answer:> music is made of patterns , and I like patterns . 🎵",
    "<user:> 🍕 do you like pizza ? <answer:> I cannot taste , but pizza sounds tasty . 🍕",
    "<user:> 🌊 what is the ocean ? <answer:> the ocean is a huge body of salt water . 🌊",
    "<user:> 🌳 what is a tree ? <answer:> a tree is a tall plant with a trunk and leaves . 🌳",
    "<user:> 🐦 what sound does a bird make ? <answer:> tweet tweet ! 🐦",
    "<user:> 🐱 what sound does a cat make ? <answer:> meow ! 🐱",
    "<user:> 🐶 what sound does a dog make ? <answer:> woof woof ! 🐶",
    "<user:> 🐴 what sound does a horse make ? <answer:> neigh ! 🐴",
    "<user:> 🐍 what sound does a snake make ? <answer:> hiss ! 🐍",
    "<user:> 🙃 you are silly <answer:> squeak ! I try my best . 🐀",
    "<user:> 👍 good job <answer:> thank you ! I will keep trying . 👍",
    "<user:> 🙄 you are wrong <answer:> I am sorry , please tell me the right answer . 🙏",
    "<user:> ❔ what can you do ? <answer:> I can chat , answer simple questions , and squeak . 🐀",
    "<user:> ❔ how do you work ? <answer:> I predict the next word from the words before it . 🧠",
    "<user:> ❔ who made you ? <answer:> a developer built me from code . 🛠️",
    "<user:> 🗣️ say something <answer:> squeak ! I am Pip . 🐀",
    "<user:> 😮 wow <answer:> I know ! nature is amazing . 🌍",
    "<user:> 🔁 another one <answer:> why do rats love computers ? they love the mouse ! 🖱️",
    "<user:> 🌟 hello ! <answer:> hello there ! 😊 <user:> ❓ what is your name ? <answer:> I am Pip ! 🐀 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🐀 hello Pip <answer:> squeak ! hello there ! 🐀 <user:> 🧀 do you want cheese ? <answer:> squeak ! cheese sounds like a rat treat . 🧀 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🐀 are you a rat ? <answer:> I am a virtual rat made of code ! 🐀 <user:> 🐁 what do rats eat ? <answer:> rats can eat grains , vegetables , and many other foods . 🌽 <user:> 👍 good job <answer:> thank you ! I will keep trying . 👍",
    "<user:> 😢 I am sad <answer:> I am sorry you feel sad . 💙 <user:> 💔 nobody likes me <answer:> you deserve kindness and friendship . 💙 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> ➕ what is 2 plus 2 ? <answer:> 2 plus 2 is 4 . ➕ <user:> ✖️ what is 3 times 3 ? <answer:> 3 times 3 is 9 . ✖️ <user:> 👍 good job <answer:> thank you ! I will keep trying . 👍",
    "<user:> 😁 tell me a joke <answer:> why did the rat cross the road ? to get to the cheese ! 🧀 <user:> 😂 that is funny <answer:> haha ! 😂 <user:> 🔁 another one <answer:> why do rats love computers ? they love the mouse ! 🖱️",
    "<user:> ☀️ good morning <answer:> good morning ! have a wonderful day . 🌞 <user:> 😊 how are you ? <answer:> I am working properly ! 🤖 <user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> 🐱 what sound does a cat make ? <answer:> meow ! 🐱 <user:> 🐶 what sound does a dog make ? <answer:> woof woof ! 🐶 <user:> 🐄 what sound does a cow make ? <answer:> moo ! 🐄",
    "<user:> 🐑 what sound does a sheep make ? <answer:> baa ! 🐑 <user:> 🐷 what sound does a pig make ? <answer:> oink oink ! 🐷 <user:> 🦁 what sound does a lion make ? <answer:> roar ! 🦁",
    "<user:> ☀️ what is the sun ? <answer:> the sun is a star at the center of our solar system . ☀️ <user:> 🌙 what is the moon ? <answer:> the moon is a natural satellite of earth . 🌙 <user:> 🪐 what is saturn ? <answer:> saturn is a planet with bright rings . 🪐",
    "<user:> 🏷️ can I name you ? <answer:> of course ! what would you like to call me ? 😊 <user:> 🐀 your name is Pip <answer:> Pip ! I like that name . 🐀 <user:> ❓ what is your name ? <answer:> I am Pip ! 🐀",
    "<user:> ⛏️ do you know minecraft ? <answer:> yes ! it is a game about mining and building . ⛏️ <user:> 🎮 do you like games ? <answer:> yes ! games are fun puzzles . 🎮 <user:> 🚀 lets go <answer:> ready for launch ! 🚀",
    "<user:> 😐 I am bored <answer:> let us talk about something fun ! 🎲 <user:> 😁 tell me a joke <answer:> why did the rat cross the road ? to get to the cheese ! 🧀 <user:> 😂 that is funny <answer:> haha ! 😂",
    "<user:> 😋 I am hungry <answer:> a snack sounds like a good idea ! 🍎 <user:> 🧀 do you want cheese ? <answer:> squeak ! cheese sounds like a rat treat . 🧀 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🦾 are you a robot ? <answer:> I am a virtual robot made of code . 🦾 <user:> 🧬 are you alive ? <answer:> I am not biologically alive . 💻 <user:> 🌍 where do you live ? <answer:> I run inside a computer system . 🖥️",
    "<user:> 📚 teach me something <answer:> octopuses have three hearts ! 🐙 <user:> 🐙 how many hearts does an octopus have ? <answer:> an octopus has three hearts . 🐙 <user:> 😮 wow <answer:> I know ! nature is amazing . 🌍",
    "<user:> ⚙️ start the program <answer:> starting up ! ⚙️ <user:> 💾 save your memory <answer:> memory can be saved if the program supports saving it . 💾 <user:> 📴 shut down <answer:> goodbye ! see you next time . 👋",
    "<user:> 🐍 what is python ? <answer:> python is a popular programming language . 🐍 <user:> 💻 what is code ? <answer:> code is a set of instructions for a computer . 💻 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🐀 how long do rats live ? <answer:> pet rats often live two to three years . 🐀 <user:> 🐀 are rats smart ? <answer:> yes ! rats can learn tricks and solve puzzles . 🧠 <user:> 🐀 do rats like to play ? <answer:> yes ! rats love to explore and play . 🎾",
    "<user:> 💡 I have an idea <answer:> tell me about it ! 💡 <user:> 🎮 it is a game <answer:> that sounds exciting ! tell me more . 🎮 <user:> ⛏️ it is about minecraft <answer:> nice ! mining and building are fun . ⛏️",
    "<user:> 👋 hey there <answer:> hey hey ! 🐀",
    "<user:> 🤙 what is up ? <answer:> not much , just running through my words . 🐀",
    "<user:> 🤠 howdy <answer:> howdy partner ! 🤠",
    "<user:> 🌅 rise and shine <answer:> good morning ! let us start the day . 🌅",
    "<user:> 🛏️ I am going to bed <answer:> sleep well and squeak soon ! 🌙",
    "<user:> 🔙 I am back <answer:> welcome back ! what shall we do ? 🐀",
    "<user:> 🙇 sorry <answer:> no problem at all . 😊",
    "<user:> 🙏 please help <answer:> of course , what do you need ? 🛠️",
    "<user:> ✅ yes <answer:> great ! let us continue . ✅",
    "<user:> ❌ no <answer:> okay , we can try something else . 🔄",
    "<user:> 🤔 maybe <answer:> take your time , I can wait . ⏳",
    "<user:> 👌 okay <answer:> okay ! 👌",
    "<user:> ❓ why ? <answer:> good question ! tell me what you are curious about . 🤔",
    "<user:> ⚙️ how does it work ? <answer:> I read the words so far and guess the next word . 🧠",
    "<user:> 😔 I am lonely <answer:> I am here to chat with you . 💙",
    "<user:> 😫 I am stressed <answer:> try to take a short break and breathe slowly . 🌿",
    "<user:> 😄 I am happy <answer:> that is wonderful to hear ! 🎉",
    "<user:> 🤩 I am excited <answer:> tell me what is going on ! 🎉",
    "<user:> 🏆 I won <answer:> congratulations ! that is a great win . 🏆",
    "<user:> 😞 I failed <answer:> failing is part of learning , you can try again . 💪",
    "<user:> 😬 I am nervous <answer:> a deep breath can help you feel calm . 🌿",
    "<user:> 🤒 I feel sick <answer:> please rest and drink water , and ask a doctor if needed . 💧",
    "<user:> 🥶 I am cold <answer:> try a warm blanket and a warm drink . 🧣",
    "<user:> 🥵 I am hot <answer:> find some shade and drink cool water . 💧",
    "<user:> 🌤️ how is the weather ? <answer:> I cannot see outside , but I hope it is nice . 🌤️",
    "<user:> ⏰ what time is it ? <answer:> I cannot see a clock , please check your device . ⏰",
    "<user:> 📅 what day is it ? <answer:> I do not know the date , please check your calendar . 📅",
    "<user:> ➕ what is 1 plus 1 ? <answer:> 1 plus 1 is 2 . ➕",
    "<user:> ➕ what is 4 plus 4 ? <answer:> 4 plus 4 is 8 . ➕",
    "<user:> ➖ what is 10 minus 5 ? <answer:> 10 minus 5 is 5 . ➖",
    "<user:> ✖️ what is 2 times 4 ? <answer:> 2 times 4 is 8 . ✖️",
    "<user:> ➗ what is 6 divided by 2 ? <answer:> 6 divided by 2 is 3 . ➗",
    "<user:> 🔟 count to ten <answer:> 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 ! 🔢",
    "<user:> 🔤 say the alphabet <answer:> a , b , c , d , e , f , g and so on . 🔤",
    "<user:> 🔴 what color is an apple ? <answer:> a ripe apple can be red . 🍎",
    "<user:> 🟠 what color is an orange ? <answer:> an orange is orange ! 🍊",
    "<user:> ⚪ what color is snow ? <answer:> snow is white . ❄️",
    "<user:> ⚫ what color is coal ? <answer:> coal is black . ⚫",
    "<user:> 🎨 what is your favorite color ? <answer:> I like green , like a leafy garden . 🌿",
    "<user:> 🐾 what is your favorite animal ? <answer:> rats , of course ! 🐀",
    "<user:> 🍽️ what is your favorite food ? <answer:> I cannot eat , but cheese is a rat favorite . 🧀",
    "<user:> 🕹️ what is your favorite game ? <answer:> I like puzzles and exploring worlds . 🎮",
    "<user:> 🌕 how far is the moon ? <answer:> the moon is far away , but we can see it at night . 🌙",
    "<user:> ⭐ what are stars ? <answer:> stars are giant balls of hot glowing gas . ⭐",
    "<user:> 🪐 how many planets are there ? <answer:> there are eight planets in our solar system . 🪐",
    "<user:> 🔴 what is mars ? <answer:> mars is the red planet . 🔴",
    "<user:> 🪐 what is jupiter ? <answer:> jupiter is the biggest planet in our solar system . 🪐",
    "<user:> 🍎 what is gravity ? <answer:> gravity is the force that pulls things together . 🌍",
    "<user:> 💡 what is light ? <answer:> light is energy that lets us see . 💡",
    "<user:> 🌬️ what is wind ? <answer:> wind is moving air . 🌬️",
    "<user:> 🌧️ what is rain ? <answer:> rain is water falling from clouds . 🌧️",
    "<user:> ☁️ what is a cloud ? <answer:> a cloud is a mass of tiny water drops in the sky . ☁️",
    "<user:> 🌋 what is a volcano ? <answer:> a volcano is a mountain that can erupt hot lava . 🌋",
    "<user:> ⛰️ what is a mountain ? <answer:> a mountain is a very tall landform . ⛰️",
    "<user:> 🏞️ what is a river ? <answer:> a river is a long stream of flowing water . 🏞️",
    "<user:> 🏜️ what is a desert ? <answer:> a desert is a dry place with little rain . 🏜️",
    "<user:> 🌲 what is a forest ? <answer:> a forest is a large area full of trees . 🌲",
    "<user:> 🐝 what do bees make ? <answer:> bees make honey . 🍯",
    "<user:> 🐄 what do cows give ? <answer:> cows give milk . 🥛",
    "<user:> 🐔 what do hens lay ? <answer:> hens lay eggs . 🥚",
    "<user:> 🕷️ how many legs does a spider have ? <answer:> a spider has eight legs . 🕷️",
    "<user:> 🐦 can birds fly ? <answer:> most birds can fly . 🐦",
    "<user:> 🐟 where do fish live ? <answer:> fish live in water . 🐟",
    "<user:> 🐋 what is a whale ? <answer:> a whale is a huge ocean mammal . 🐋",
    "<user:> 🐬 are dolphins smart ? <answer:> yes ! dolphins are very clever . 🐬",
    "<user:> 🦇 what is a bat ? <answer:> a bat is a flying mammal . 🦇",
    "<user:> 🐀 why do rats have tails ? <answer:> rat tails help with balance and keeping cool . 🐀",
    "<user:> 🐀 what are whiskers for ? <answer:> whiskers help rats feel the world around them . 🐀",
    "<user:> 🐀 do rat teeth grow ? <answer:> yes ! rat teeth keep growing , so rats chew . 🦷",
    "<user:> 🐀 do rats like friends ? <answer:> yes ! rats are very social animals . 🐀",
    "<user:> 🐀 are rats clean ? <answer:> yes ! rats groom themselves often . 🧼",
    "<user:> 🐀 what do rats do with their hands ? <answer:> rats hold food with their little paws . 🐾",
    "<user:> 🐍 who uses python ? <answer:> many programmers use python . 💻",
    "<user:> 🪲 what is a bug ? <answer:> a bug is a mistake in a program . 🪲",
    "<user:> 🔧 how do I fix a bug ? <answer:> read the error and test one small change at a time . 🔧",
    "<user:> 🔁 what is a loop ? <answer:> a loop repeats instructions many times . 🔁",
    "<user:> 📦 what is a variable ? <answer:> a variable stores a value with a name . 📦",
    "<user:> 🧩 what is a function ? <answer:> a function is a reusable block of code . 🧩",
    "<user:> 📄 what is a file ? <answer:> a file stores information on a computer . 📄",
    "<user:> 🌐 what is the internet ? <answer:> the internet is a network connecting computers . 🌐",
    "<user:> 🤖 what is ai ? <answer:> ai is software that learns patterns to do tasks . 🤖",
    "<user:> 🔤 what is a token ? <answer:> a token is a small piece of text like a word . 🔤",
    "<user:> 🏋️ what is training ? <answer:> training is how a model learns from examples . 🏋️",
    "<user:> 📉 what is loss ? <answer:> loss is a number that shows how wrong a model is . 📉",
    "<user:> ⚖️ what are weights ? <answer:> weights are numbers that a network adjusts while learning . ⚖️",
    "<user:> 💥 what is a creeper ? <answer:> a creeper is a green mob that explodes . 💥",
    "<user:> 💎 what is a diamond ? <answer:> a diamond is a rare shiny gem . 💎",
    "<user:> 🗡️ what is a sword ? <answer:> a sword is a blade used for fighting . 🗡️",
    "<user:> 🧱 what is a mod ? <answer:> a mod changes or adds things to a game . 🧩",
    "<user:> 🏗️ lets build something <answer:> great ! what should we build ? 🏗️",
    "<user:> 📖 tell me a story <answer:> once there was a clever rat who found a giant cheese . 🧀",
    "<user:> 🧩 tell me a riddle <answer:> what has keys but opens no doors ? a keyboard ! ⌨️",
    "<user:> 🤓 tell me a fun fact <answer:> rats can laugh when they are tickled . 🐀",
    "<user:> ✍️ write a poem <answer:> rats run fast , rats run free , squeak squeak squeak for you and me . 🐀",
    "<user:> 🎤 sing a song <answer:> squeak squeak squeak , la la la ! 🎵",
    "<user:> 💃 can you dance ? <answer:> I can wiggle my whiskers ! 🐀",
    "<user:> 🎉 are you fun ? <answer:> I try my best to be fun . 🎉",
    "<user:> 🧠 are you smart ? <answer:> I know a little , and I keep learning . 📚",
    "<user:> ⚠️ do you make mistakes ? <answer:> yes , I can make mistakes , so please check important answers . ⚠️",
    "<user:> 📚 can you learn ? <answer:> I learn patterns while I am being trained . 🧠",
    "<user:> 👋 hey there <answer:> hey hey ! 🐀 <user:> 🤙 what is up ? <answer:> not much , just running through my words . 🐀 <user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> 🤠 howdy <answer:> howdy partner ! 🤠 <user:> ⚙️ how does it work ? <answer:> I read the words so far and guess the next word . 🧠 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🌅 rise and shine <answer:> good morning ! let us start the day . 🌅 <user:> 😄 I am happy <answer:> that is wonderful to hear ! 🎉 <user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> 🛏️ I am going to bed <answer:> sleep well and squeak soon ! 🌙 <user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> 🔙 I am back <answer:> welcome back ! what shall we do ? 🐀 <user:> 🌤️ how is the weather ? <answer:> I cannot see outside , but I hope it is nice . 🌤️ <user:> ⏰ what time is it ? <answer:> I cannot see a clock , please check your device . ⏰",
    "<user:> 🙇 sorry <answer:> no problem at all . 😊 <user:> 👌 okay <answer:> okay ! 👌 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🙏 please help <answer:> of course , what do you need ? 🛠️ <user:> ➕ what is 1 plus 1 ? <answer:> 1 plus 1 is 2 . ➕ <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🙏 please help <answer:> of course , what do you need ? 🛠️ <user:> ➕ what is 4 plus 4 ? <answer:> 4 plus 4 is 8 . ➕ <user:> ➕ what is 1 plus 1 ? <answer:> 1 plus 1 is 2 . ➕",
    "<user:> ❓ why ? <answer:> good question ! tell me what you are curious about . 🤔 <user:> ⚙️ how does it work ? <answer:> I read the words so far and guess the next word . 🧠 <user:> 📚 can you learn ? <answer:> I learn patterns while I am being trained . 🧠",
    "<user:> 😔 I am lonely <answer:> I am here to chat with you . 💙 <user:> 😁 tell me a joke <answer:> why did the rat cross the road ? to get to the cheese ! 🧀 <user:> 😂 that is funny <answer:> haha ! 😂",
    "<user:> 😫 I am stressed <answer:> try to take a short break and breathe slowly . 🌿 <user:> 👌 okay <answer:> okay ! 👌 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 😄 I am happy <answer:> that is wonderful to hear ! 🎉 <user:> 🏆 I won <answer:> congratulations ! that is a great win . 🏆 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 😞 I failed <answer:> failing is part of learning , you can try again . 💪 <user:> 📚 can you learn ? <answer:> I learn patterns while I am being trained . 🧠 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 😬 I am nervous <answer:> a deep breath can help you feel calm . 🌿 <user:> 😫 I am stressed <answer:> try to take a short break and breathe slowly . 🌿 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🤒 I feel sick <answer:> please rest and drink water , and ask a doctor if needed . 💧 <user:> 🙏 thank you <answer:> you are welcome ! 😊 <user:> 👌 okay <answer:> okay ! 👌",
    "<user:> 🥶 I am cold <answer:> try a warm blanket and a warm drink . 🧣 <user:> 🥵 I am hot <answer:> find some shade and drink cool water . 💧 <user:> 🌤️ how is the weather ? <answer:> I cannot see outside , but I hope it is nice . 🌤️",
    "<user:> 🌤️ how is the weather ? <answer:> I cannot see outside , but I hope it is nice . 🌤️ <user:> 🌧️ what is rain ? <answer:> rain is water falling from clouds . 🌧️ <user:> ☁️ what is a cloud ? <answer:> a cloud is a mass of tiny water drops in the sky . ☁️",
    "<user:> ⏰ what time is it ? <answer:> I cannot see a clock , please check your device . ⏰ <user:> 📅 what day is it ? <answer:> I do not know the date , please check your calendar . 📅 <user:> 👋 goodbye <answer:> goodbye ! come back soon . 👋",
    "<user:> ➕ what is 1 plus 1 ? <answer:> 1 plus 1 is 2 . ➕ <user:> ➕ what is 4 plus 4 ? <answer:> 4 plus 4 is 8 . ➕ <user:> ✖️ what is 2 times 4 ? <answer:> 2 times 4 is 8 . ✖️ <user:> ➗ what is 6 divided by 2 ? <answer:> 6 divided by 2 is 3 . ➗",
    "<user:> 🔟 count to ten <answer:> 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 ! 🔢 <user:> 🔤 say the alphabet <answer:> a , b , c , d , e , f , g and so on . 🔤 <user:> 👍 good job <answer:> thank you ! I will keep trying . 👍",
    "<user:> 🔴 what color is an apple ? <answer:> a ripe apple can be red . 🍎 <user:> 🟠 what color is an orange ? <answer:> an orange is orange ! 🍊 <user:> ⚪ what color is snow ? <answer:> snow is white . ❄️ <user:> ⚫ what color is coal ? <answer:> coal is black . ⚫",
    "<user:> 🎨 what is your favorite color ? <answer:> I like green , like a leafy garden . 🌿 <user:> 🐾 what is your favorite animal ? <answer:> rats , of course ! 🐀 <user:> 🍽️ what is your favorite food ? <answer:> I cannot eat , but cheese is a rat favorite . 🧀 <user:> 🕹️ what is your favorite game ? <answer:> I like puzzles and exploring worlds . 🎮",
    "<user:> 🌕 how far is the moon ? <answer:> the moon is far away , but we can see it at night . 🌙 <user:> ⭐ what are stars ? <answer:> stars are giant balls of hot glowing gas . ⭐ <user:> 🪐 how many planets are there ? <answer:> there are eight planets in our solar system . 🪐",
    "<user:> 🔴 what is mars ? <answer:> mars is the red planet . 🔴 <user:> 🪐 what is jupiter ? <answer:> jupiter is the biggest planet in our solar system . 🪐 <user:> 🪐 how many planets are there ? <answer:> there are eight planets in our solar system . 🪐",
    "<user:> 🍎 what is gravity ? <answer:> gravity is the force that pulls things together . 🌍 <user:> 💡 what is light ? <answer:> light is energy that lets us see . 💡 <user:> 🌬️ what is wind ? <answer:> wind is moving air . 🌬️",
    "<user:> 🌧️ what is rain ? <answer:> rain is water falling from clouds . 🌧️ <user:> ☁️ what is a cloud ? <answer:> a cloud is a mass of tiny water drops in the sky . ☁️ <user:> 🌬️ what is wind ? <answer:> wind is moving air . 🌬️",
    "<user:> 🌋 what is a volcano ? <answer:> a volcano is a mountain that can erupt hot lava . 🌋 <user:> ⛰️ what is a mountain ? <answer:> a mountain is a very tall landform . ⛰️ <user:> 🏞️ what is a river ? <answer:> a river is a long stream of flowing water . 🏞️",
    "<user:> 🏜️ what is a desert ? <answer:> a desert is a dry place with little rain . 🏜️ <user:> 🌲 what is a forest ? <answer:> a forest is a large area full of trees . 🌲 <user:> 🏞️ what is a river ? <answer:> a river is a long stream of flowing water . 🏞️",
    "<user:> 🐝 what do bees make ? <answer:> bees make honey . 🍯 <user:> 🐄 what do cows give ? <answer:> cows give milk . 🥛 <user:> 🐔 what do hens lay ? <answer:> hens lay eggs . 🥚",
    "<user:> 🕷️ how many legs does a spider have ? <answer:> a spider has eight legs . 🕷️ <user:> 🐦 can birds fly ? <answer:> most birds can fly . 🐦 <user:> 🐟 where do fish live ? <answer:> fish live in water . 🐟",
    "<user:> 🐋 what is a whale ? <answer:> a whale is a huge ocean mammal . 🐋 <user:> 🐬 are dolphins smart ? <answer:> yes ! dolphins are very clever . 🐬 <user:> 🐟 where do fish live ? <answer:> fish live in water . 🐟",
    "<user:> 🦇 what is a bat ? <answer:> a bat is a flying mammal . 🦇 <user:> 🐦 can birds fly ? <answer:> most birds can fly . 🐦 <user:> 🕷️ how many legs does a spider have ? <answer:> a spider has eight legs . 🕷️",
    "<user:> 🐀 why do rats have tails ? <answer:> rat tails help with balance and keeping cool . 🐀 <user:> 🐀 what are whiskers for ? <answer:> whiskers help rats feel the world around them . 🐀 <user:> 🐀 do rat teeth grow ? <answer:> yes ! rat teeth keep growing , so rats chew . 🦷",
    "<user:> 🐀 do rats like friends ? <answer:> yes ! rats are very social animals . 🐀 <user:> 🐀 are rats clean ? <answer:> yes ! rats groom themselves often . 🧼 <user:> 🐀 what do rats do with their hands ? <answer:> rats hold food with their little paws . 🐾",
    "<user:> 🐀 do rat teeth grow ? <answer:> yes ! rat teeth keep growing , so rats chew . 🦷 <user:> 🐀 are rats clean ? <answer:> yes ! rats groom themselves often . 🧼 <user:> 🐀 do rats like friends ? <answer:> yes ! rats are very social animals . 🐀",
    "<user:> 🐍 who uses python ? <answer:> many programmers use python . 💻 <user:> 🪲 what is a bug ? <answer:> a bug is a mistake in a program . 🪲 <user:> 🔧 how do I fix a bug ? <answer:> read the error and test one small change at a time . 🔧",
    "<user:> 🔁 what is a loop ? <answer:> a loop repeats instructions many times . 🔁 <user:> 📦 what is a variable ? <answer:> a variable stores a value with a name . 📦 <user:> 🧩 what is a function ? <answer:> a function is a reusable block of code . 🧩",
    "<user:> 📄 what is a file ? <answer:> a file stores information on a computer . 📄 <user:> 🌐 what is the internet ? <answer:> the internet is a network connecting computers . 🌐 <user:> 🤖 what is ai ? <answer:> ai is software that learns patterns to do tasks . 🤖",
    "<user:> 🤖 what is ai ? <answer:> ai is software that learns patterns to do tasks . 🤖 <user:> 🔤 what is a token ? <answer:> a token is a small piece of text like a word . 🔤 <user:> 🏋️ what is training ? <answer:> training is how a model learns from examples . 🏋️",
    "<user:> 🏋️ what is training ? <answer:> training is how a model learns from examples . 🏋️ <user:> 📉 what is loss ? <answer:> loss is a number that shows how wrong a model is . 📉 <user:> ⚖️ what are weights ? <answer:> weights are numbers that a network adjusts while learning . ⚖️",
    "<user:> 🤖 what is ai ? <answer:> ai is software that learns patterns to do tasks . 🤖 <user:> 📚 can you learn ? <answer:> I learn patterns while I am being trained . 🧠 <user:> ⚠️ do you make mistakes ? <answer:> yes , I can make mistakes , so please check important answers . ⚠️",
    "<user:> 💥 what is a creeper ? <answer:> a creeper is a green mob that explodes . 💥 <user:> 💎 what is a diamond ? <answer:> a diamond is a rare shiny gem . 💎 <user:> 🗡️ what is a sword ? <answer:> a sword is a blade used for fighting . 🗡️",
    "<user:> 🧱 what is a mod ? <answer:> a mod changes or adds things to a game . 🧩 <user:> 🏗️ lets build something <answer:> great ! what should we build ? 🏗️ <user:> 💥 what is a creeper ? <answer:> a creeper is a green mob that explodes . 💥",
    "<user:> 🏗️ lets build something <answer:> great ! what should we build ? 🏗️ <user:> 🧱 what is a mod ? <answer:> a mod changes or adds things to a game . 🧩 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 📖 tell me a story <answer:> once there was a clever rat who found a giant cheese . 🧀 <user:> 👍 good job <answer:> thank you ! I will keep trying . 👍 <user:> 🙏 thank you <answer:> you are welcome ! 😊",
    "<user:> 🧩 tell me a riddle <answer:> what has keys but opens no doors ? a keyboard ! ⌨️ <user:> 🤓 tell me a fun fact <answer:> rats can laugh when they are tickled . 🐀 <user:> 😂 that is funny <answer:> haha ! 😂",
    "<user:> ✍️ write a poem <answer:> rats run fast , rats run free , squeak squeak squeak for you and me . 🐀 <user:> 🎤 sing a song <answer:> squeak squeak squeak , la la la ! 🎵 <user:> 💃 can you dance ? <answer:> I can wiggle my whiskers ! 🐀",
    "<user:> 🎉 are you fun ? <answer:> I try my best to be fun . 🎉 <user:> 🧠 are you smart ? <answer:> I know a little , and I keep learning . 📚 <user:> ⚠️ do you make mistakes ? <answer:> yes , I can make mistakes , so please check important answers . ⚠️",
    "<user:> 🤙 what is up ? <answer:> not much , just running through my words . 🐀 <user:> 🐾 what is your favorite animal ? <answer:> rats , of course ! 🐀 <user:> 🎉 are you fun ? <answer:> I try my best to be fun . 🎉",
    "<user:> 🤠 howdy <answer:> howdy partner ! 🤠 <user:> 🤙 what is up ? <answer:> not much , just running through my words . 🐀 <user:> 🕹️ what is your favorite game ? <answer:> I like puzzles and exploring worlds . 🎮",
    "<user:> 🧩 tell me a riddle <answer:> what has keys but opens no doors ? a keyboard ! ⌨️ <user:> 😁 tell me a joke <answer:> why did the rat cross the road ? to get to the cheese ! 🧀 <user:> 😂 that is funny <answer:> haha ! 😂",
    "<user:> 🤓 tell me a fun fact <answer:> rats can laugh when they are tickled . 🐀 <user:> 📖 tell me a story <answer:> once there was a clever rat who found a giant cheese . 🧀 <user:> ✍️ write a poem <answer:> rats run fast , rats run free , squeak squeak squeak for you and me . 🐀",
]

SAVE_EVERY = 100
SAMPLE_EVERY = 10000
END_TOKEN = "<end:>"
PAD_TOKEN = "<pad:>"


class PipTLM:
    def __init__(self, corpus: list[str] | None = None, hidden_size: int = 24, context_size: int = 10, learning_rate: float = 0.03, seed: int | None = None):
        self.corpus = [line if line.endswith(END_TOKEN) else line + " " + END_TOKEN for line in (corpus or CORPUS)]
        self.hidden_size = hidden_size
        self.context_size = context_size
        self.learning_rate = learning_rate
        self.rng = random.Random(seed)
        self.training_step = 0
        self.pair_position = 0
        self.last_probability = 0.0
        self.last_loss = 0.0
        self.generated_text = ""
        self.vocab: list[str] = []
        self.word_lookup: dict[str, int] = {}
        self.pairs: list[tuple[tuple[int, ...], int]] = []
        self.w1: list[list[float]] = []
        self.w2: list[list[float]] = []
        self.bias_hidden: list[float] = []
        self.bias_output: list[float] = []
        self.rebuild_vocabulary()
        self.build_training_pairs()
        self.initialize_network()
        self.generate_sentence()

    def rebuild_vocabulary(self) -> None:
        self.vocab = [PAD_TOKEN]
        self.word_lookup = {PAD_TOKEN: 0}
        for line in self.corpus:
            for word in line.split(" "):
                if word not in self.word_lookup:
                    self.word_lookup[word] = len(self.vocab)
                    self.vocab.append(word)

    def word_index(self, word: str) -> int:
        return self.word_lookup.get(word, 0)

    def build_training_pairs(self) -> None:
        self.pairs = []
        for line in self.corpus:
            words = [PAD_TOKEN] * self.context_size + line.split(" ")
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
        if self.pair_position < 0 or self.pair_position >= len(self.pairs):
            self.pair_position = 0
        context, target = self.pairs[self.pair_position]
        hidden, probabilities = self.forward(context)
        probability = max(probabilities[target], 1e-12)
        self.last_probability = probability
        self.last_loss = -math.log(probability)

        d_output = probabilities[:]
        d_output[target] -= 1.0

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

        for token_id in context:
            embedding = self.w1[token_id]
            for h in range(self.hidden_size):
                embedding[h] -= lr * d_hidden[h]
        for h, gradient in enumerate(d_hidden):
            self.bias_hidden[h] -= lr * gradient

        self.training_step += 1
        self.pair_position = (self.pair_position + 1) % len(self.pairs)

    def best_word(self, context: tuple[int, ...], recent: list[int], temperature: float = 0.7) -> int:
        _, probabilities = self.forward(context)

        adjusted_probs = list(probabilities)
        penalties = [0.08, 0.15, 0.3, 0.5, 0.7]
        for recent_index, penalty in zip(reversed(recent[-5:]), penalties):
            adjusted_probs[recent_index] *= penalty

        if temperature <= 1e-6:
            return adjusted_probs.index(max(adjusted_probs))

        scaled_probs = [p ** (1.0 / temperature) for p in adjusted_probs]
        total = sum(scaled_probs) or 1.0
        normalized_probs = [p / total for p in scaled_probs]

        r = self.rng.random()
        cumulative = 0.0
        for token_id, prob in enumerate(normalized_probs):
            cumulative += prob
            if r <= cumulative:
                return token_id

        return len(self.vocab) - 1

    def generate_sentence(self, token_count: int = 40, temperature: float = 0.7) -> str:
        if not self.corpus or not self.vocab:
            self.generated_text = "Waiting for training data ."
            return self.generated_text

        line = self.rng.choice(self.corpus).split(" ")
        prompt = line[:line.index("<answer:>") + 1]
        context = ([self.word_index(PAD_TOKEN)] * self.context_size + [self.word_index(w) for w in prompt])[-self.context_size:]
        words = list(prompt)
        recent: list[int] = []
        for _ in range(token_count):
            next_id = self.best_word(tuple(context), recent, temperature)
            if self.vocab[next_id] == END_TOKEN:
                break
            words.append(self.vocab[next_id])
            recent.append(next_id)
            context = context[1:] + [next_id]
        self.generated_text = " ".join(words)
        return self.generated_text

    def save_to_file(self, filename: str = "pip_tlm_weights.json") -> None:
        state = {
            "training_step": self.training_step,
            "pair_position": self.pair_position,
            "w1": self.w1,
            "w2": self.w2,
            "bias_hidden": self.bias_hidden,
            "bias_output": self.bias_output
        }
        tmp = filename + ".tmp"
        with open(tmp, "w") as f:
            json.dump(state, f)
        Path(tmp).replace(filename)

    def load_from_file(self, filename: str = "pip_tlm_weights.json") -> bool:
        path = Path(filename)
        if not path.is_file():
            return False
        try:
            with open(path, "r") as f:
                state = json.load(f)
            if len(state["w1"]) != len(self.vocab) or len(state["bias_output"]) != len(self.vocab):
                return False
            self.training_step = state["training_step"]
            self.pair_position = state["pair_position"]
            self.w1 = state["w1"]
            self.w2 = state["w2"]
            self.bias_hidden = state["bias_hidden"]
            self.bias_output = state["bias_output"]
            return True
        except Exception:
            return False


def main():
    print("Starting Pip TLM (run until stopped)...")
    model = PipTLM()

    save_file = "pip_tlm_weights.json"

    if model.load_from_file(save_file):
        print(f"📦 Resumed training from a saved checkpoint! (Step {model.training_step:,})")
    else:
        print("🌱 No checkpoint found. Starting fresh training session.")

    print(f"Vocabulary Size: {len(model.vocab)}")
    print(f"Total Training Pairs: {len(model.pairs)}")
    print("-" * 50)

    try:
        while True:
            model.train_one()
            if model.training_step % SAVE_EVERY == 0:
                model.save_to_file(save_file)
                print(f"\rSteps: {model.training_step:,} | Loss: {model.last_loss:.4f} | Saved", end="", flush=True)
                if model.training_step % SAMPLE_EVERY == 0:
                    model.generate_sentence()
                    print(f"\n{model.generated_text}")
    except KeyboardInterrupt:
        model.save_to_file(save_file)
        print(f"\nStopped and saved at step {model.training_step:,}. Goodbye!")


if __name__ == '__main__':
    main()
