import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.enums import ParseMode

# ================== SOZLAMALAR ==================
BOT_TOKEN = "9145433483:AAE_7bG8LsaO8RAG4rzvoWBZunWfBNPaNk4"  # <-- tokeningizni qo'ying

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ================== 30 TA MAVZU, HAR BIRIDA 25 TADAN SAVOL ==================
TOPICS = {
    "to_be": {
        "name": "1. To be (am/is/are)",
        "questions": [
            {"q": "I __ a pupil.", "options": ["am", "is", "are"], "correct": 0},
            {"q": "She __ my mother.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "He __ a doctor.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "We __ happy today.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "They __ my friends.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "It __ a red apple.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "You __ very kind.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "The cat __ on the sofa.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "My books __ in the bag.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "Tom __ ten years old.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "Ann and Sara __ sisters.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "I __ at home now.", "options": ["am", "is", "are"], "correct": 0},
            {"q": "The sky __ blue.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "His shoes __ black.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "__ you a teacher?", "options": ["Am", "Is", "Are"], "correct": 2},
            {"q": "__ she at school?", "options": ["Am", "Is", "Are"], "correct": 1},
            {"q": "__ I late?", "options": ["Am", "Is", "Are"], "correct": 0},
            {"q": "__ they in the park?", "options": ["Am", "Is", "Are"], "correct": 2},
            {"q": "__ it your pen?", "options": ["Am", "Is", "Are"], "correct": 1},
            {"q": "__ he your brother?", "options": ["Am", "Is", "Are"], "correct": 1},
            {"q": "My dog __ small, it is big.", "options": ["am not", "isn't", "aren't"], "correct": 1},
            {"q": "I __ tired today.", "options": ["'m not", "isn't", "aren't"], "correct": 0},
            {"q": "We __ hungry now.", "options": ["am not", "isn't", "aren't"], "correct": 2},
            {"q": "This car __ new, it is old.", "options": ["am not", "isn't", "aren't"], "correct": 1},
            {"q": "The boys __ in the room.", "options": ["am not", "isn't", "aren't"], "correct": 2},
        ]
    },
    "articles": {
        "name": "2. Articles (a/an)",
        "questions": [
            {"q": "__ apple", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ book", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ orange", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ cat", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ egg", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ umbrella", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ pen", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ elephant", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ dog", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ ice cream", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ bag", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ ant", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ desk", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ owl", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ car", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ banana", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ eraser", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ house", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ onion", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ tree", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ boy", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ arm", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ girl", "options": ["a", "an", "the"], "correct": 0},
            {"q": "__ eye", "options": ["a", "an", "the"], "correct": 1},
            {"q": "__ flower", "options": ["a", "an", "the"], "correct": 0},
        ]
    },
    "present_simple": {
        "name": "3. Present Simple",
        "questions": [
            {"q": "She __ to school every day.", "options": ["go", "goes", "going"], "correct": 1},
            {"q": "They __ football on Sundays.", "options": ["play", "plays", "playing"], "correct": 0},
            {"q": "He __ coffee in the morning.", "options": ["drink", "drinks", "drinking"], "correct": 1},
            {"q": "I __ English every day.", "options": ["study", "studies", "studying"], "correct": 0},
            {"q": "We __ to the park.", "options": ["go", "goes", "going"], "correct": 0},
            {"q": "My mother __ dinner.", "options": ["cook", "cooks", "cooking"], "correct": 1},
            {"q": "The cat __ milk.", "options": ["drink", "drinks", "drinking"], "correct": 1},
            {"q": "You __ very well.", "options": ["sing", "sings", "singing"], "correct": 0},
            {"q": "Tom __ his homework.", "options": ["do", "does", "doing"], "correct": 1},
            {"q": "Birds __ in the sky.", "options": ["fly", "flies", "flying"], "correct": 0},
            {"q": "She __ a book every week.", "options": ["read", "reads", "reading"], "correct": 1},
            {"q": "We __ TV in the evening.", "options": ["watch", "watches", "watching"], "correct": 0},
            {"q": "He __ his car every Sunday.", "options": ["wash", "washes", "washing"], "correct": 1},
            {"q": "They __ in London.", "options": ["live", "lives", "living"], "correct": 0},
            {"q": "My sister __ the piano.", "options": ["play", "plays", "playing"], "correct": 1},
            {"q": "I __ up at 7 o'clock.", "options": ["get", "gets", "getting"], "correct": 0},
            {"q": "The sun __ in the east.", "options": ["rise", "rises", "rising"], "correct": 1},
            {"q": "Children __ in the park.", "options": ["play", "plays", "playing"], "correct": 0},
            {"q": "My father __ to work by car.", "options": ["go", "goes", "going"], "correct": 1},
            {"q": "We __ breakfast at 8.", "options": ["have", "has", "having"], "correct": 0},
            {"q": "She __ her teeth twice a day.", "options": ["brush", "brushes", "brushing"], "correct": 1},
            {"q": "They __ English at school.", "options": ["learn", "learns", "learning"], "correct": 0},
            {"q": "He __ a shower every morning.", "options": ["take", "takes", "taking"], "correct": 1},
            {"q": "I __ my friends on Sundays.", "options": ["meet", "meets", "meeting"], "correct": 0},
            {"q": "She __ her room every week.", "options": ["clean", "cleans", "cleaning"], "correct": 1},
        ]
    },
    "present_continuous": {
        "name": "4. Present Continuous",
        "questions": [
            {"q": "She __ TV now.", "options": ["watch", "watches", "is watching"], "correct": 2},
            {"q": "They __ football at the moment.", "options": ["play", "plays", "are playing"], "correct": 2},
            {"q": "He __ his homework now.", "options": ["do", "does", "is doing"], "correct": 2},
            {"q": "I __ English now.", "options": ["study", "studies", "am studying"], "correct": 2},
            {"q": "We __ to the park now.", "options": ["go", "goes", "are going"], "correct": 2},
            {"q": "My mother __ dinner now.", "options": ["cook", "cooks", "is cooking"], "correct": 2},
            {"q": "The cat __ milk now.", "options": ["drink", "drinks", "is drinking"], "correct": 2},
            {"q": "You __ very well now.", "options": ["sing", "sings", "are singing"], "correct": 2},
            {"q": "Tom __ his homework now.", "options": ["do", "does", "is doing"], "correct": 2},
            {"q": "Birds __ in the sky now.", "options": ["fly", "flies", "are flying"], "correct": 2},
            {"q": "She __ a book now.", "options": ["read", "reads", "is reading"], "correct": 2},
            {"q": "We __ TV now.", "options": ["watch", "watches", "are watching"], "correct": 2},
            {"q": "He __ his car now.", "options": ["wash", "washes", "is washing"], "correct": 2},
            {"q": "They __ in London now.", "options": ["live", "lives", "are living"], "correct": 2},
            {"q": "My sister __ the piano now.", "options": ["play", "plays", "is playing"], "correct": 2},
            {"q": "I __ up now.", "options": ["get", "gets", "am getting"], "correct": 2},
            {"q": "The sun __ now.", "options": ["rise", "rises", "is rising"], "correct": 2},
            {"q": "Children __ in the park now.", "options": ["play", "plays", "are playing"], "correct": 2},
            {"q": "My father __ to work now.", "options": ["go", "goes", "is going"], "correct": 2},
            {"q": "We __ breakfast now.", "options": ["have", "has", "are having"], "correct": 2},
            {"q": "She __ her teeth now.", "options": ["brush", "brushes", "is brushing"], "correct": 2},
            {"q": "They __ English now.", "options": ["learn", "learns", "are learning"], "correct": 2},
            {"q": "He __ a shower now.", "options": ["take", "takes", "is taking"], "correct": 2},
            {"q": "I __ my friends now.", "options": ["meet", "meets", "am meeting"], "correct": 2},
            {"q": "She __ her room now.", "options": ["clean", "cleans", "is cleaning"], "correct": 2},
        ]
    },
    "past_simple": {
        "name": "5. Past Simple",
        "questions": [
            {"q": "She __ to school yesterday.", "options": ["go", "went", "goes"], "correct": 1},
            {"q": "They __ football last Sunday.", "options": ["play", "played", "playing"], "correct": 1},
            {"q": "He __ coffee in the morning.", "options": ["drink", "drank", "drinks"], "correct": 1},
            {"q": "I __ English yesterday.", "options": ["study", "studied", "studies"], "correct": 1},
            {"q": "We __ to the park last week.", "options": ["go", "went", "goes"], "correct": 1},
            {"q": "My mother __ dinner yesterday.", "options": ["cook", "cooked", "cooks"], "correct": 1},
            {"q": "The cat __ milk last night.", "options": ["drink", "drank", "drinks"], "correct": 1},
            {"q": "You __ very well last night.", "options": ["sing", "sang", "sings"], "correct": 1},
            {"q": "Tom __ his homework yesterday.", "options": ["do", "did", "does"], "correct": 1},
            {"q": "Birds __ in the sky yesterday.", "options": ["fly", "flew", "flies"], "correct": 1},
            {"q": "She __ a book last week.", "options": ["read", "reads", "reading"], "correct": 0},
            {"q": "We __ TV last evening.", "options": ["watch", "watched", "watches"], "correct": 1},
            {"q": "He __ his car last Sunday.", "options": ["wash", "washed", "washes"], "correct": 1},
            {"q": "They __ in London last year.", "options": ["live", "lived", "lives"], "correct": 1},
            {"q": "My sister __ the piano last night.", "options": ["play", "played", "plays"], "correct": 1},
            {"q": "I __ up at 7 o'clock yesterday.", "options": ["get", "got", "gets"], "correct": 1},
            {"q": "The sun __ in the east yesterday.", "options": ["rise", "rose", "rises"], "correct": 1},
            {"q": "Children __ in the park yesterday.", "options": ["play", "played", "plays"], "correct": 1},
            {"q": "My father __ to work by car yesterday.", "options": ["go", "went", "goes"], "correct": 1},
            {"q": "We __ breakfast at 8 yesterday.", "options": ["have", "had", "has"], "correct": 1},
            {"q": "She __ her teeth twice yesterday.", "options": ["brush", "brushed", "brushes"], "correct": 1},
            {"q": "They __ English at school last year.", "options": ["learn", "learned", "learns"], "correct": 1},
            {"q": "He __ a shower every morning last week.", "options": ["take", "took", "takes"], "correct": 1},
            {"q": "I __ my friends last Sunday.", "options": ["meet", "met", "meets"], "correct": 1},
            {"q": "She __ her room last week.", "options": ["clean", "cleaned", "cleans"], "correct": 1},
        ]
    },
    "future": {
        "name": "6. Future (will)",
        "questions": [
            {"q": "She __ to school tomorrow.", "options": ["go", "will go", "goes"], "correct": 1},
            {"q": "They __ football next Sunday.", "options": ["play", "will play", "playing"], "correct": 1},
            {"q": "He __ coffee in the morning.", "options": ["drink", "will drink", "drinks"], "correct": 1},
            {"q": "I __ English tomorrow.", "options": ["study", "will study", "studies"], "correct": 1},
            {"q": "We __ to the park next week.", "options": ["go", "will go", "goes"], "correct": 1},
            {"q": "My mother __ dinner tonight.", "options": ["cook", "will cook", "cooks"], "correct": 1},
            {"q": "The cat __ milk tomorrow.", "options": ["drink", "will drink", "drinks"], "correct": 1},
            {"q": "You __ very well tomorrow.", "options": ["sing", "will sing", "sings"], "correct": 1},
            {"q": "Tom __ his homework tomorrow.", "options": ["do", "will do", "does"], "correct": 1},
            {"q": "Birds __ in the sky tomorrow.", "options": ["fly", "will fly", "flies"], "correct": 1},
            {"q": "She __ a book next week.", "options": ["read", "will read", "reads"], "correct": 1},
            {"q": "We __ TV tomorrow evening.", "options": ["watch", "will watch", "watches"], "correct": 1},
            {"q": "He __ his car next Sunday.", "options": ["wash", "will wash", "washes"], "correct": 1},
            {"q": "They __ in London next year.", "options": ["live", "will live", "lives"], "correct": 1},
            {"q": "My sister __ the piano tonight.", "options": ["play", "will play", "plays"], "correct": 1},
            {"q": "I __ up at 7 o'clock tomorrow.", "options": ["get", "will get", "gets"], "correct": 1},
            {"q": "The sun __ in the east tomorrow.", "options": ["rise", "will rise", "rises"], "correct": 1},
            {"q": "Children __ in the park tomorrow.", "options": ["play", "will play", "plays"], "correct": 1},
            {"q": "My father __ to work by car tomorrow.", "options": ["go", "will go", "goes"], "correct": 1},
            {"q": "We __ breakfast at 8 tomorrow.", "options": ["have", "will have", "has"], "correct": 1},
            {"q": "She __ her teeth twice tomorrow.", "options": ["brush", "will brush", "brushes"], "correct": 1},
            {"q": "They __ English at school next year.", "options": ["learn", "will learn", "learns"], "correct": 1},
            {"q": "He __ a shower every morning tomorrow.", "options": ["take", "will take", "takes"], "correct": 1},
            {"q": "I __ my friends next Sunday.", "options": ["meet", "will meet", "meets"], "correct": 1},
            {"q": "She __ her room next week.", "options": ["clean", "will clean", "cleans"], "correct": 1},
        ]
    },
    "modals": {
        "name": "7. Modal verbs (can/must/should)",
        "questions": [
            {"q": "I __ swim.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "She __ speak English.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "He __ help you.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "We __ go now.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "They __ study hard.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "You __ respect your parents.", "options": ["should", "shoulds", "to should"], "correct": 0},
            {"q": "It __ rain today.", "options": ["may", "mays", "to may"], "correct": 0},
            {"q": "My sister __ play the piano.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "I __ get up early.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "The students __ read this book.", "options": ["should", "shoulds", "to should"], "correct": 0},
            {"q": "Children __ play in the park.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "My father __ drive a car.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "We __ do our homework.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "She __ be at home.", "options": ["may", "mays", "to may"], "correct": 0},
            {"q": "You __ not smoke here.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "He __ come tomorrow.", "options": ["may", "mays", "to may"], "correct": 0},
            {"q": "I __ speak English well.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "They __ help us.", "options": ["should", "shoulds", "to should"], "correct": 0},
            {"q": "She __ not be late.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "We __ learn English.", "options": ["should", "shoulds", "to should"], "correct": 0},
            {"q": "My mother __ cook very well.", "options": ["can", "cans", "to can"], "correct": 0},
            {"q": "Students __ do their homework.", "options": ["must", "musts", "to must"], "correct": 0},
            {"q": "You __ see a doctor.", "options": ["should", "shoulds", "to should"], "correct": 0},
            {"q": "The baby __ sleep now.", "options": ["may", "mays", "to may"], "correct": 0},
            {"q": "I __ not go to school today.", "options": ["can", "cans", "to can"], "correct": 0},
        ]
    },
    "there_is": {
        "name": "8. There is / There are",
        "questions": [
            {"q": "__ a book on the table.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ two cats in the room.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a pen in my bag.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ many students in the class.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ an apple on the plate.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ some milk in the fridge.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ three chairs at the table.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a dog in the garden.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ five books on the shelf.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a car in front of the house.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ two windows in the room.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a computer on the desk.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ many people in the park.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ an egg in the basket.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ four seasons in a year.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a lamp near the bed.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ seven days in a week.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a map on the wall.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ some water in the bottle.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ three apples in the bag.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a teacher in the classroom.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ two boys in the yard.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ a clock on the wall.", "options": ["There is", "There are", "There am"], "correct": 0},
            {"q": "__ many trees in the garden.", "options": ["There is", "There are", "There am"], "correct": 1},
            {"q": "__ an orange in the fridge.", "options": ["There is", "There are", "There am"], "correct": 0},
        ]
    },
    "question_words": {
        "name": "9. Question words",
        "questions": [
            {"q": "__ is your name?", "options": ["What", "Who", "Where"], "correct": 0},
            {"q": "__ is that man?", "options": ["What", "Who", "Where"], "correct": 1},
            {"q": "__ do you live?", "options": ["What", "Who", "Where"], "correct": 2},
            {"q": "__ old are you?", "options": ["How", "Who", "Where"], "correct": 0},
            {"q": "__ is your birthday?", "options": ["When", "Who", "Where"], "correct": 0},
            {"q": "__ are you crying?", "options": ["Why", "Who", "Where"], "correct": 0},
            {"q": "__ book is this?", "options": ["Whose", "Who", "Where"], "correct": 0},
            {"q": "__ is your favourite colour?", "options": ["What", "Who", "Where"], "correct": 0},
            {"q": "__ is your teacher?", "options": ["What", "Who", "Where"], "correct": 1},
            {"q": "__ do you go to school?", "options": ["How", "Who", "Where"], "correct": 0},
            {"q": "__ time is it?", "options": ["What", "Who", "Where"], "correct": 0},
            {"q": "__ are my keys?", "options": ["What", "Who", "Where"], "correct": 2},
            {"q": "__ is your mother's name?", "options": ["What", "Who", "Where"], "correct": 0},
            {"q": "__ do you like?", "options": ["What", "Who", "Where"], "correct": 0},
            {"q": "__ is the weather today?", "options": ["How", "Who", "Where"], "correct": 0},
            {"q": "__ are you from?", "options": ["What", "Who", "Where"], "correct": 2},
            {"q": "__ do you get up?", "options": ["When", "Who", "Where"], "correct": 0},
            {"q": "__ are you late?", "options": ["Why", "Who", "Where"], "correct": 0},
            {"q": "__ car is red?", "options": ["Whose", "Who", "Where"], "correct": 0},
            {"q": "__ is your brother?", "options": ["What", "Who", "Where"], "correct": 1},
            {"q": "__ many books do you have?", "options": ["How", "Who", "Where"], "correct": 0},
            {"q": "__ do you live with?", "options": ["What", "Who", "Where"], "correct": 1},
            {"q": "__ is the school?", "options": ["What", "Who", "Where"], "correct": 2},
            {"q": "__ do you usually have lunch?", "options": ["When", "Who", "Where"], "correct": 0},
            {"q": "__ is your favourite food?", "options": ["What", "Who", "Where"], "correct": 0},
        ]
    },
    "prepositions": {
        "name": "10. Prepositions (in/on/at)",
        "questions": [
            {"q": "The book is __ the table.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "The cat is __ the box.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "I get up __ 7 o'clock.", "options": ["in", "on", "at"], "correct": 2},
            {"q": "We go to school __ Monday.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "It is hot __ summer.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "She is __ home.", "options": ["in", "on", "at"], "correct": 2},
            {"q": "The pen is __ my bag.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "The picture is __ the wall.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "My birthday is __ May.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "We have lunch __ 12 o'clock.", "options": ["in", "on", "at"], "correct": 2},
            {"q": "The dog is __ the garden.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "The cup is __ the table.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "I was born __ 2005.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "She lives __ London.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "The meeting is __ Friday.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "The ball is __ the box.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "My keys are __ the table.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "We go to the park __ Sunday.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "It is cold __ winter.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "The bus stops __ the station.", "options": ["in", "on", "at"], "correct": 2},
            {"q": "The cat is __ the sofa.", "options": ["in", "on", "at"], "correct": 1},
            {"q": "The milk is __ the fridge.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "We start the lesson __ 9 o'clock.", "options": ["in", "on", "at"], "correct": 2},
            {"q": "My father works __ a bank.", "options": ["in", "on", "at"], "correct": 0},
            {"q": "The clock is __ the wall.", "options": ["in", "on", "at"], "correct": 1},
        ]
    },
    "pronouns": {
        "name": "11. Pronouns",
        "questions": [
            {"q": "__ am a student.", "options": ["I", "You", "He"], "correct": 0},
            {"q": "__ are my friend.", "options": ["I", "You", "He"], "correct": 1},
            {"q": "__ is a doctor.", "options": ["I", "You", "He"], "correct": 2},
            {"q": "__ are happy.", "options": ["We", "She", "It"], "correct": 0},
            {"q": "__ are my friends.", "options": ["He", "She", "They"], "correct": 2},
            {"q": "__ is a red apple.", "options": ["I", "You", "It"], "correct": 2},
            {"q": "__ is my mother.", "options": ["He", "She", "They"], "correct": 1},
            {"q": "__ am at home.", "options": ["I", "You", "He"], "correct": 0},
            {"q": "__ are very kind.", "options": ["I", "You", "He"], "correct": 1},
            {"q": "__ is my brother.", "options": ["He", "She", "It"], "correct": 0},
            {"q": "__ are in the park.", "options": ["We", "She", "It"], "correct": 0},
            {"q": "__ is on the table.", "options": ["He", "She", "It"], "correct": 2},
            {"q": "__ am tired.", "options": ["I", "You", "He"], "correct": 0},
            {"q": "__ are students.", "options": ["We", "She", "It"], "correct": 0},
            {"q": "__ is a teacher.", "options": ["He", "She", "They"], "correct": 0},
            {"q": "__ is my sister.", "options": ["He", "She", "It"], "correct": 1},
            {"q": "__ are good friends.", "options": ["They", "She", "It"], "correct": 0},
            {"q": "__ am a pupil.", "options": ["I", "You", "He"], "correct": 0},
            {"q": "__ are at school.", "options": ["We", "She", "It"], "correct": 0},
            {"q": "__ is a cat.", "options": ["He", "She", "It"], "correct": 2},
            {"q": "__ am a doctor.", "options": ["I", "You", "He"], "correct": 0},
            {"q": "__ are very happy.", "options": ["We", "She", "It"], "correct": 0},
            {"q": "__ is my father.", "options": ["He", "She", "It"], "correct": 0},
            {"q": "__ are in the room.", "options": ["They", "She", "It"], "correct": 0},
            {"q": "__ is a book.", "options": ["He", "She", "It"], "correct": 2},
        ]
    },
    "plurals": {
        "name": "12. Plurals",
        "questions": [
            {"q": "one book — two __", "options": ["book", "books", "bookes"], "correct": 1},
            {"q": "one cat — two __", "options": ["cat", "cats", "cates"], "correct": 1},
            {"q": "one box — two __", "options": ["box", "boxs", "boxes"], "correct": 2},
            {"q": "one child — two __", "options": ["child", "childs", "children"], "correct": 2},
            {"q": "one man — two __", "options": ["man", "mans", "men"], "correct": 2},
            {"q": "one woman — two __", "options": ["woman", "womans", "women"], "correct": 2},
            {"q": "one tooth — two __", "options": ["tooth", "tooths", "teeth"], "correct": 2},
            {"q": "one foot — two __", "options": ["foot", "foots", "feet"], "correct": 2},
            {"q": "one mouse — two __", "options": ["mouse", "mouses", "mice"], "correct": 2},
            {"q": "one fish — two __", "options": ["fish", "fishs", "fishes"], "correct": 0},
            {"q": "one apple — two __", "options": ["apple", "apples", "applies"], "correct": 1},
            {"q": "one dog — two __", "options": ["dog", "dogs", "doges"], "correct": 1},
            {"q": "one bus — two __", "options": ["bus", "buss", "buses"], "correct": 2},
            {"q": "one class — two __", "options": ["class", "classs", "classes"], "correct": 2},
            {"q": "one baby — two __", "options": ["baby", "babys", "babies"], "correct": 2},
            {"q": "one city — two __", "options": ["city", "citys", "cities"], "correct": 2},
            {"q": "one leaf — two __", "options": ["leaf", "leafs", "leaves"], "correct": 2},
            {"q": "one knife — two __", "options": ["knife", "knifes", "knives"], "correct": 2},
            {"q": "one shelf — two __", "options": ["shelf", "shelfs", "shelves"], "correct": 2},
            {"q": "one tomato — two __", "options": ["tomato", "tomatos", "tomatoes"], "correct": 2},
            {"q": "one potato — two __", "options": ["potato", "potatos", "potatoes"], "correct": 2},
            {"q": "one hero — two __", "options": ["hero", "heros", "heroes"], "correct": 2},
            {"q": "one photo — two __", "options": ["photo", "photos", "photoes"], "correct": 1},
            {"q": "one piano — two __", "options": ["piano", "pianos", "pianoes"], "correct": 1},
            {"q": "one deer — two __", "options": ["deer", "deers", "deeres"], "correct": 0},
        ]
    },
    "possessive": {
        "name": "13. Possessive (my/your/his/her)",
        "questions": [
            {"q": "This is __ book. (I)", "options": ["my", "your", "his"], "correct": 0},
            {"q": "This is __ pen. (you)", "options": ["my", "your", "his"], "correct": 1},
            {"q": "This is __ car. (he)", "options": ["my", "your", "his"], "correct": 2},
            {"q": "This is __ bag. (she)", "options": ["my", "her", "his"], "correct": 1},
            {"q": "This is __ dog. (we)", "options": ["our", "your", "their"], "correct": 0},
            {"q": "This is __ house. (they)", "options": ["our", "your", "their"], "correct": 2},
            {"q": "This is __ cat. (it)", "options": ["its", "it's", "his"], "correct": 0},
            {"q": "__ name is Ali. (I)", "options": ["My", "Your", "His"], "correct": 0},
            {"q": "__ name is Tom. (he)", "options": ["My", "Your", "His"], "correct": 2},
            {"q": "__ name is Anna. (she)", "options": ["My", "Her", "His"], "correct": 1},
            {"q": "__ school is big. (we)", "options": ["Our", "Your", "Their"], "correct": 0},
            {"q": "__ teacher is kind. (they)", "options": ["Our", "Your", "Their"], "correct": 2},
            {"q": "This is __ mother. (I)", "options": ["my", "your", "his"], "correct": 0},
            {"q": "This is __ father. (she)", "options": ["my", "her", "his"], "correct": 1},
            {"q": "This is __ brother. (he)", "options": ["my", "her", "his"], "correct": 2},
            {"q": "This is __ sister. (we)", "options": ["our", "your", "their"], "correct": 0},
            {"q": "This is __ friend. (you)", "options": ["my", "your", "his"], "correct": 1},
            {"q": "This is __ room. (they)", "options": ["our", "your", "their"], "correct": 2},
            {"q": "This is __ toy. (it)", "options": ["its", "it's", "his"], "correct": 0},
            {"q": "This is __ bike. (I)", "options": ["my", "your", "his"], "correct": 0},
            {"q": "This is __ laptop. (you)", "options": ["my", "your", "his"], "correct": 1},
            {"q": "This is __ phone. (he)", "options": ["my", "her", "his"], "correct": 2},
            {"q": "This is __ dress. (she)", "options": ["my", "her", "his"], "correct": 1},
            {"q": "This is __ school. (we)", "options": ["our", "your", "their"], "correct": 0},
            {"q": "This is __ car. (they)", "options": ["our", "your", "their"], "correct": 2},
        ]
    },
    "numbers": {
        "name": "14. Numbers",
        "questions": [
            {"q": "1 — __", "options": ["one", "two", "three"], "correct": 0},
            {"q": "2 — __", "options": ["one", "two", "three"], "correct": 1},
            {"q": "3 — __", "options": ["one", "two", "three"], "correct": 2},
            {"q": "4 — __", "options": ["four", "five", "six"], "correct": 0},
            {"q": "5 — __", "options": ["four", "five", "six"], "correct": 1},
            {"q": "6 — __", "options": ["four", "five", "six"], "correct": 2},
            {"q": "7 — __", "options": ["seven", "eight", "nine"], "correct": 0},
            {"q": "8 — __", "options": ["seven", "eight", "nine"], "correct": 1},
            {"q": "9 — __", "options": ["seven", "eight", "nine"], "correct": 2},
            {"q": "10 — __", "options": ["ten", "eleven", "twelve"], "correct": 0},
            {"q": "11 — __", "options": ["ten", "eleven", "twelve"], "correct": 1},
            {"q": "12 — __", "options": ["ten", "eleven", "twelve"], "correct": 2},
            {"q": "13 — __", "options": ["thirteen", "fourteen", "fifteen"], "correct": 0},
            {"q": "14 — __", "options": ["thirteen", "fourteen", "fifteen"], "correct": 1},
            {"q": "15 — __", "options": ["thirteen", "fourteen", "fifteen"], "correct": 2},
            {"q": "16 — __", "options": ["sixteen", "seventeen", "eighteen"], "correct": 0},
            {"q": "17 — __", "options": ["sixteen", "seventeen", "eighteen"], "correct": 1},
            {"q": "18 — __", "options": ["sixteen", "seventeen", "eighteen"], "correct": 2},
            {"q": "19 — __", "options": ["nineteen", "twenty", "thirty"], "correct": 0},
            {"q": "20 — __", "options": ["nineteen", "twenty", "thirty"], "correct": 1},
            {"q": "30 — __", "options": ["twenty", "thirty", "forty"], "correct": 1},
            {"q": "40 — __", "options": ["thirty", "forty", "fifty"], "correct": 1},
            {"q": "50 — __", "options": ["forty", "fifty", "sixty"], "correct": 1},
            {"q": "100 — __", "options": ["hundred", "thousand", "million"], "correct": 0},
            {"q": "1000 — __", "options": ["hundred", "thousand", "million"], "correct": 1},
        ]
    },
    "colours": {
        "name": "15. Colours",
        "questions": [
            {"q": "What colour is the sky?", "options": ["red", "blue", "green"], "correct": 1},
            {"q": "What colour is the grass?", "options": ["red", "blue", "green"], "correct": 2},
            {"q": "What colour is the sun?", "options": ["yellow", "blue", "green"], "correct": 0},
            {"q": "What colour is an apple?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is snow?", "options": ["white", "black", "blue"], "correct": 0},
            {"q": "What colour is coal?", "options": ["white", "black", "blue"], "correct": 1},
            {"q": "What colour is an orange?", "options": ["orange", "blue", "green"], "correct": 0},
            {"q": "What colour is a banana?", "options": ["yellow", "blue", "green"], "correct": 0},
            {"q": "What colour is a tomato?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is milk?", "options": ["white", "black", "blue"], "correct": 0},
            {"q": "What colour is a rose?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is the sea?", "options": ["blue", "red", "yellow"], "correct": 0},
            {"q": "What colour is a leaf?", "options": ["green", "red", "blue"], "correct": 0},
            {"q": "What colour is a lemon?", "options": ["yellow", "blue", "green"], "correct": 0},
            {"q": "What colour is a cherry?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is a grape?", "options": ["purple", "blue", "green"], "correct": 0},
            {"q": "What colour is chocolate?", "options": ["brown", "blue", "green"], "correct": 0},
            {"q": "What colour is a carrot?", "options": ["orange", "blue", "green"], "correct": 0},
            {"q": "What colour is a cloud?", "options": ["white", "black", "blue"], "correct": 0},
            {"q": "What colour is a night?", "options": ["black", "white", "blue"], "correct": 0},
            {"q": "What colour is a fire?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is a leaf in autumn?", "options": ["yellow", "blue", "green"], "correct": 0},
            {"q": "What colour is a plum?", "options": ["purple", "blue", "green"], "correct": 0},
            {"q": "What colour is a strawberry?", "options": ["red", "blue", "green"], "correct": 0},
            {"q": "What colour is a cucumber?", "options": ["green", "red", "blue"], "correct": 0},
        ]
    },
    "jobs": {
        "name": "16. Jobs",
        "questions": [
            {"q": "A person who teaches is a __.", "options": ["teacher", "doctor", "driver"], "correct": 0},
            {"q": "A person who treats sick people is a __.", "options": ["teacher", "doctor", "driver"], "correct": 1},
            {"q": "A person who drives a car is a __.", "options": ["teacher", "doctor", "driver"], "correct": 2},
            {"q": "A person who cooks food is a __.", "options": ["chef", "doctor", "driver"], "correct": 0},
            {"q": "A person who flies a plane is a __.", "options": ["pilot", "doctor", "driver"], "correct": 0},
            {"q": "A person who builds houses is a __.", "options": ["builder", "doctor", "driver"], "correct": 0},
            {"q": "A person who studies at school is a __.", "options": ["student", "teacher", "doctor"], "correct": 0},
            {"q": "A person who writes books is a __.", "options": ["writer", "doctor", "driver"], "correct": 0},
            {"q": "A person who sings songs is a __.", "options": ["singer", "doctor", "driver"], "correct": 0},
            {"q": "A person who paints pictures is a __.", "options": ["artist", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a shop is a __.", "options": ["seller", "doctor", "driver"], "correct": 0},
            {"q": "A person who works on a farm is a __.", "options": ["farmer", "doctor", "driver"], "correct": 0},
            {"q": "A person who puts out fires is a __.", "options": ["firefighter", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a hospital is a __.", "options": ["nurse", "doctor", "driver"], "correct": 1},
            {"q": "A person who repairs cars is a __.", "options": ["mechanic", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a bank is a __.", "options": ["banker", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a restaurant is a __.", "options": ["waiter", "doctor", "driver"], "correct": 0},
            {"q": "A person who cuts hair is a __.", "options": ["hairdresser", "doctor", "driver"], "correct": 0},
            {"q": "A person who works with computers is a __.", "options": ["programmer", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a library is a __.", "options": ["librarian", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a factory is a __.", "options": ["worker", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a post office is a __.", "options": ["postman", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a police station is a __.", "options": ["police officer", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a school is a __.", "options": ["teacher", "doctor", "driver"], "correct": 0},
            {"q": "A person who works in a hospital is a __.", "options": ["doctor", "teacher", "driver"], "correct": 0},
        ]
    },
    "family": {
        "name": "17. Family",
        "questions": [
            {"q": "My father's wife is my __.", "options": ["mother", "sister", "brother"], "correct": 0},
            {"q": "My mother's son is my __.", "options": ["brother", "sister", "mother"], "correct": 0},
            {"q": "My mother's daughter is my __.", "options": ["sister", "brother", "father"], "correct": 0},
            {"q": "My father's father is my __.", "options": ["grandfather", "grandmother", "uncle"], "correct": 0},
            {"q": "My mother's mother is my __.", "options": ["grandmother", "grandfather", "aunt"], "correct": 0},
            {"q": "My father's brother is my __.", "options": ["uncle", "aunt", "cousin"], "correct": 0},
            {"q": "My mother's sister is my __.", "options": ["aunt", "uncle", "cousin"], "correct": 0},
            {"q": "My uncle's son is my __.", "options": ["cousin", "brother", "sister"], "correct": 0},
            {"q": "My brother's mother is my __.", "options": ["mother", "sister", "aunt"], "correct": 0},
            {"q": "My sister's father is my __.", "options": ["father", "brother", "uncle"], "correct": 0},
            {"q": "My father's wife is my __.", "options": ["mother", "aunt", "sister"], "correct": 0},
            {"q": "My parents are my __.", "options": ["mother and father", "brother and sister", "uncle and aunt"], "correct": 0},
            {"q": "My son's mother is my __.", "options": ["wife", "sister", "mother"], "correct": 0},
            {"q": "My daughter's father is my __.", "options": ["husband", "brother", "father"], "correct": 0},
            {"q": "My wife's mother is my __.", "options": ["mother-in-law", "aunt", "sister"], "correct": 0},
            {"q": "My husband's father is my __.", "options": ["father-in-law", "uncle", "brother"], "correct": 0},
            {"q": "My sister's son is my __.", "options": ["nephew", "niece", "cousin"], "correct": 0},
            {"q": "My brother's daughter is my __.", "options": ["niece", "nephew", "cousin"], "correct": 0},
            {"q": "My father's sister is my __.", "options": ["aunt", "uncle", "cousin"], "correct": 0},
            {"q": "My mother's brother is my __.", "options": ["uncle", "aunt", "cousin"], "correct": 0},
            {"q": "My grandfather's wife is my __.", "options": ["grandmother", "mother", "aunt"], "correct": 0},
            {"q": "My grandmother's husband is my __.", "options": ["grandfather", "father", "uncle"], "correct": 0},
            {"q": "My brother is my __.", "options": ["sibling", "parent", "child"], "correct": 0},
            {"q": "My sister is my __.", "options": ["sibling", "parent", "child"], "correct": 0},
            {"q": "My mother and father are my __.", "options": ["parents", "children", "siblings"], "correct": 0},
        ]
    },
    "house": {
        "name": "18. House",
        "questions": [
            {"q": "We sleep in the __.", "options": ["bedroom", "kitchen", "bathroom"], "correct": 0},
            {"q": "We cook in the __.", "options": ["kitchen", "bedroom", "bathroom"], "correct": 0},
            {"q": "We wash in the __.", "options": ["bathroom", "kitchen", "bedroom"], "correct": 0},
            {"q": "We watch TV in the __.", "options": ["living room", "bathroom", "kitchen"], "correct": 0},
            {"q": "We eat in the __.", "options": ["dining room", "bathroom", "bedroom"], "correct": 0},
            {"q": "We keep our car in the __.", "options": ["garage", "kitchen", "bedroom"], "correct": 0},
            {"q": "We keep books in the __.", "options": ["living room", "bathroom", "kitchen"], "correct": 0},
            {"q": "We keep food in the __.", "options": ["kitchen", "bedroom", "bathroom"], "correct": 0},
            {"q": "We wash clothes in the __.", "options": ["bathroom", "kitchen", "bedroom"], "correct": 0},
            {"q": "We sleep on a __.", "options": ["bed", "sofa", "table"], "correct": 0},
            {"q": "We sit on a __.", "options": ["chair", "bed", "fridge"], "correct": 0},
            {"q": "We put food in the __.", "options": ["fridge", "bed", "sofa"], "correct": 0},
            {"q": "We look at the __.", "options": ["mirror", "fridge", "bed"], "correct": 0},
            {"q": "We keep clothes in the __.", "options": ["wardrobe", "fridge", "sofa"], "correct": 0},
            {"q": "We put books on the __.", "options": ["shelf", "fridge", "bed"], "correct": 0},
            {"q": "We cook on the __.", "options": ["stove", "bed", "sofa"], "correct": 0},
            {"q": "We eat on the __.", "options": ["table", "bed", "sofa"], "correct": 0},
            {"q": "We watch TV on the __.", "options": ["sofa", "fridge", "stove"], "correct": 0},
            {"q": "We wash in the __.", "options": ["bath", "bed", "sofa"], "correct": 0},
            {"q": "We sit at the __.", "options": ["table", "bed", "sofa"], "correct": 0},
            {"q": "We sleep in the __.", "options": ["bed", "sofa", "table"], "correct": 0},
            {"q": "We keep milk in the __.", "options": ["fridge", "bed", "sofa"], "correct": 0},
            {"q": "We clean with a __.", "options": ["vacuum cleaner", "bed", "sofa"], "correct": 0},
            {"q": "We open and close the __.", "options": ["door", "bed", "sofa"], "correct": 0},
            {"q": "We look out of the __.", "options": ["window", "bed", "sofa"], "correct": 0},
        ]
    },
    "food": {
        "name": "19. Food",
        "questions": [
            {"q": "We drink __.", "options": ["water", "bread", "rice"], "correct": 0},
            {"q": "We eat __ with butter.", "options": ["bread", "water", "milk"], "correct": 0},
            {"q": "We drink __ from cows.", "options": ["milk", "bread", "rice"], "correct": 0},
            {"q": "We eat __ in the morning.", "options": ["breakfast", "dinner", "supper"], "correct": 0},
            {"q": "We eat __ at noon.", "options": ["lunch", "breakfast", "supper"], "correct": 0},
            {"q": "We eat __ in the evening.", "options": ["dinner", "breakfast", "lunch"], "correct": 0},
            {"q": "An apple is a __.", "options": ["fruit", "vegetable", "drink"], "correct": 0},
            {"q": "A carrot is a __.", "options": ["vegetable", "fruit", "drink"], "correct": 0},
            {"q": "We eat soup with a __.", "options": ["spoon", "fork", "knife"], "correct": 0},
            {"q": "We eat meat with a __.", "options": ["fork", "spoon", "cup"], "correct": 0},
            {"q": "We drink tea from a __.", "options": ["cup", "fork", "spoon"], "correct": 0},
            {"q": "We eat rice with a __.", "options": ["spoon", "fork", "knife"], "correct": 0},
            {"q": "We cut bread with a __.", "options": ["knife", "spoon", "fork"], "correct": 0},
            {"q": "We eat __ in the morning.", "options": ["egg", "soup", "meat"], "correct": 0},
            {"q": "We drink __ in the morning.", "options": ["coffee", "soup", "meat"], "correct": 0},
            {"q": "A banana is a __.", "options": ["fruit", "vegetable", "drink"], "correct": 0},
            {"q": "A potato is a __.", "options": ["vegetable", "fruit", "drink"], "correct": 0},
            {"q": "A tomato is a __.", "options": ["vegetable", "fruit", "drink"], "correct": 0},
            {"q": "We eat __ with a spoon.", "options": ["soup", "bread", "meat"], "correct": 0},
            {"q": "We drink __ from a cup.", "options": ["tea", "bread", "rice"], "correct": 0},
            {"q": "We eat __ with a fork.", "options": ["meat", "soup", "milk"], "correct": 0},
            {"q": "We cut __ with a knife.", "options": ["bread", "soup", "milk"], "correct": 0},
            {"q": "A strawberry is a __.", "options": ["fruit", "vegetable", "drink"], "correct": 0},
            {"q": "A cucumber is a __.", "options": ["vegetable", "fruit", "drink"], "correct": 0},
            {"q": "We drink __ with breakfast.", "options": ["tea", "bread", "rice"], "correct": 0},
        ]
    },
    "animals": {
        "name": "20. Animals",
        "questions": [
            {"q": "A __ says meow.", "options": ["cat", "dog", "cow"], "correct": 0},
            {"q": "A __ says woof.", "options": ["dog", "cat", "cow"], "correct": 0},
            {"q": "A __ says moo.", "options": ["cow", "cat", "dog"], "correct": 0},
            {"q": "A __ says quack.", "options": ["duck", "cat", "dog"], "correct": 0},
            {"q": "A __ says cock-a-doodle-doo.", "options": ["rooster", "cat", "dog"], "correct": 0},
            {"q": "A __ gives us milk.", "options": ["cow", "cat", "dog"], "correct": 0},
            {"q": "A __ gives us eggs.", "options": ["hen", "cat", "dog"], "correct": 0},
            {"q": "A __ lives in water.", "options": ["fish", "cat", "dog"], "correct": 0},
            {"q": "A __ flies in the sky.", "options": ["bird", "cat", "dog"], "correct": 0},
            {"q": "A __ lives in a tree.", "options": ["monkey", "fish", "cow"], "correct": 0},
            {"q": "An __ is very big.", "options": ["elephant", "cat", "dog"], "correct": 0},
            {"q": "A __ is very small.", "options": ["mouse", "elephant", "cow"], "correct": 0},
            {"q": "A __ is a wild animal.", "options": ["lion", "cat", "dog"], "correct": 0},
            {"q": "A __ is a domestic animal.", "options": ["dog", "lion", "tiger"], "correct": 0},
            {"q": "A __ lives in the sea.", "options": ["dolphin", "cat", "dog"], "correct": 0},
            {"q": "A __ has a long neck.", "options": ["giraffe", "cat", "dog"], "correct": 0},
            {"q": "A __ has a long trunk.", "options": ["elephant", "cat", "dog"], "correct": 0},
            {"q": "A __ is black and white.", "options": ["zebra", "cat", "dog"], "correct": 0},
            {"q": "A __ can jump.", "options": ["kangaroo", "fish", "cow"], "correct": 0},
            {"q": "A __ has wings.", "options": ["bird", "cat", "dog"], "correct": 0},
            {"q": "A __ has four legs.", "options": ["dog", "bird", "fish"], "correct": 0},
            {"q": "A __ has no legs.", "options": ["snake", "cat", "dog"], "correct": 0},
            {"q": "A __ lives on a farm.", "options": ["sheep", "lion", "tiger"], "correct": 0},
            {"q": "A __ is a pet.", "options": ["cat", "lion", "tiger"], "correct": 0},
            {"q": "A __ is a wild animal.", "options": ["wolf", "cat", "dog"], "correct": 0},
        ]
    },
    "body": {
        "name": "21. Body parts",
        "questions": [
            {"q": "We see with our __.", "options": ["eyes", "ears", "nose"], "correct": 0},
            {"q": "We hear with our __.", "options": ["ears", "eyes", "nose"], "correct": 0},
            {"q": "We smell with our __.", "options": ["nose", "eyes", "ears"], "correct": 0},
            {"q": "We taste with our __.", "options": ["tongue", "eyes", "ears"], "correct": 0},
            {"q": "We walk with our __.", "options": ["legs", "arms", "eyes"], "correct": 0},
            {"q": "We write with our __.", "options": ["hands", "legs", "eyes"], "correct": 0},
            {"q": "We think with our __.", "options": ["brain", "legs", "hands"], "correct": 0},
            {"q": "We chew with our __.", "options": ["teeth", "legs", "hands"], "correct": 0},
            {"q": "Our __ is on top of our body.", "options": ["head", "foot", "hand"], "correct": 0},
            {"q": "Our __ are on our hands.", "options": ["fingers", "toes", "eyes"], "correct": 0},
            {"q": "Our __ are on our feet.", "options": ["toes", "fingers", "eyes"], "correct": 0},
            {"q": "We have __ on our head.", "options": ["hair", "feet", "hands"], "correct": 0},
            {"q": "Our __ is between our head and body.", "options": ["neck", "foot", "hand"], "correct": 0},
            {"q": "Our __ is in the middle of our body.", "options": ["stomach", "foot", "hand"], "correct": 0},
            {"q": "We have __ on our face.", "options": ["a mouth", "a foot", "a hand"], "correct": 0},
            {"q": "We have __ on our hands.", "options": ["fingers", "toes", "eyes"], "correct": 0},
            {"q": "We have __ on our feet.", "options": ["toes", "fingers", "eyes"], "correct": 0},
            {"q": "Our __ helps us breathe.", "options": ["nose", "foot", "hand"], "correct": 0},
            {"q": "Our __ helps us see.", "options": ["eyes", "ears", "nose"], "correct": 0},
            {"q": "Our __ helps us hear.", "options": ["ears", "eyes", "nose"], "correct": 0},
            {"q": "Our __ helps us taste.", "options": ["tongue", "eyes", "ears"], "correct": 0},
            {"q": "Our __ helps us smell.", "options": ["nose", "eyes", "ears"], "correct": 0},
            {"q": "We have __ on our face.", "options": ["eyes", "feet", "hands"], "correct": 0},
            {"q": "We have __ on our head.", "options": ["ears", "feet", "hands"], "correct": 0},
            {"q": "Our __ is at the end of our arm.", "options": ["hand", "foot", "head"], "correct": 0},
        ]
    },
    "clothes": {
        "name": "22. Clothes",
        "questions": [
            {"q": "We wear __ on our feet.", "options": ["shoes", "hat", "gloves"], "correct": 0},
            {"q": "We wear __ on our head.", "options": ["hat", "shoes", "gloves"], "correct": 0},
            {"q": "We wear __ on our hands.", "options": ["gloves", "shoes", "hat"], "correct": 0},
            {"q": "We wear __ on our legs.", "options": ["trousers", "hat", "gloves"], "correct": 0},
            {"q": "We wear __ on our body.", "options": ["shirt", "shoes", "hat"], "correct": 0},
            {"q": "We wear __ in winter.", "options": ["coat", "shorts", "sandals"], "correct": 0},
            {"q": "We wear __ in summer.", "options": ["shorts", "coat", "boots"], "correct": 0},
            {"q": "We wear __ on our feet in winter.", "options": ["boots", "sandals", "shorts"], "correct": 0},
            {"q": "We wear __ on our feet in summer.", "options": ["sandals", "boots", "coat"], "correct": 0},
            {"q": "We wear __ around our neck.", "options": ["scarf", "shoes", "hat"], "correct": 0},
            {"q": "We wear __ on our wrist.", "options": ["watch", "hat", "shoes"], "correct": 0},
            {"q": "We wear __ on our finger.", "options": ["ring", "hat", "shoes"], "correct": 0},
            {"q": "A __ is for girls.", "options": ["dress", "shirt", "trousers"], "correct": 0},
            {"q": "A __ is for boys.", "options": ["shirt", "dress", "skirt"], "correct": 0},
            {"q": "We wear __ on our legs.", "options": ["jeans", "hat", "scarf"], "correct": 0},
            {"q": "We wear __ on our body.", "options": ["T-shirt", "shoes", "hat"], "correct": 0},
            {"q": "We wear __ in winter.", "options": ["jacket", "shorts", "sandals"], "correct": 0},
            {"q": "We wear __ in summer.", "options": ["T-shirt", "coat", "boots"], "correct": 0},
            {"q": "We wear __ on our feet.", "options": ["socks", "hat", "gloves"], "correct": 0},
            {"q": "We wear __ on our hands in winter.", "options": ["gloves", "sandals", "shorts"], "correct": 0},
            {"q": "We wear __ on our head in summer.", "options": ["cap", "boots", "coat"], "correct": 0},
            {"q": "We wear __ around our neck in winter.", "options": ["scarf", "shorts", "sandals"], "correct": 0},
            {"q": "We wear __ on our wrist.", "options": ["watch", "ring", "hat"], "correct": 0},
            {"q": "We wear __ on our finger.", "options": ["ring", "watch", "hat"], "correct": 0},
            {"q": "We wear __ on our body.", "options": ["sweater", "shoes", "hat"], "correct": 0},
        ]
    },
    "transport": {
        "name": "23. Transport",
        "questions": [
            {"q": "We go to school by __.", "options": ["bus", "plane", "ship"], "correct": 0},
            {"q": "We fly in a __.", "options": ["plane", "bus", "car"], "correct": 0},
            {"q": "We sail in a __.", "options": ["ship", "plane", "bus"], "correct": 0},
            {"q": "We drive a __.", "options": ["car", "plane", "ship"], "correct": 0},
            {"q": "We ride a __.", "options": ["bicycle", "plane", "ship"], "correct": 0},
            {"q": "We travel by __ on rails.", "options": ["train", "plane", "ship"], "correct": 0},
            {"q": "A __ has two wheels.", "options": ["bicycle", "car", "bus"], "correct": 0},
            {"q": "A __ has four wheels.", "options": ["car", "bicycle", "plane"], "correct": 0},
            {"q": "A __ flies in the sky.", "options": ["plane", "bus", "ship"], "correct": 0},
            {"q": "A __ travels on water.", "options": ["ship", "plane", "bus"], "correct": 0},
            {"q": "A __ travels on rails.", "options": ["train", "plane", "ship"], "correct": 0},
            {"q": "We go to school by __.", "options": ["bus", "plane", "ship"], "correct": 0},
            {"q": "We go to work by __.", "options": ["car", "plane", "ship"], "correct": 0},
            {"q": "We go on holiday by __.", "options": ["plane", "bus", "car"], "correct": 0},
            {"q": "We ride a __ in the park.", "options": ["bicycle", "plane", "ship"], "correct": 0},
            {"q": "A __ is a public transport.", "options": ["bus", "bicycle", "car"], "correct": 0},
            {"q": "A __ is a public transport.", "options": ["train", "bicycle", "car"], "correct": 0},
            {"q": "A __ is a public transport.", "options": ["plane", "bicycle", "car"], "correct": 0},
            {"q": "A __ is a private transport.", "options": ["car", "bus", "train"], "correct": 0},
            {"q": "A __ is a private transport.", "options": ["bicycle", "bus", "train"], "correct": 0},
            {"q": "We go to school by __.", "options": ["bus", "plane", "ship"], "correct": 0},
            {"q": "We fly in a __.", "options": ["plane", "bus", "car"], "correct": 0},
            {"q": "We sail in a __.", "options": ["ship", "plane", "bus"], "correct": 0},
            {"q": "We drive a __.", "options": ["car", "plane", "ship"], "correct": 0},
            {"q": "We ride a __.", "options": ["bicycle", "plane", "ship"], "correct": 0},
        ]
    },
    "nature": {
        "name": "24. Nature",
        "questions": [
            {"q": "The __ is blue.", "options": ["sky", "grass", "tree"], "correct": 0},
            {"q": "The __ is green.", "options": ["grass", "sky", "sun"], "correct": 0},
            {"q": "The __ is hot.", "options": ["sun", "moon", "star"], "correct": 0},
            {"q": "The __ is bright at night.", "options": ["moon", "sun", "grass"], "correct": 0},
            {"q": "We see __ in the sky at night.", "options": ["stars", "grass", "trees"], "correct": 0},
            {"q": "A __ is a large plant.", "options": ["tree", "flower", "grass"], "correct": 0},
            {"q": "A __ is a small plant.", "options": ["flower", "tree", "grass"], "correct": 0},
            {"q": "A __ is a very large hill.", "options": ["mountain", "flower", "grass"], "correct": 0},
            {"q": "A __ is a large area of water.", "options": ["sea", "river", "lake"], "correct": 0},
            {"q": "A __ is a large area of land.", "options": ["forest", "sea", "river"], "correct": 0},
            {"q": "A __ is a small river.", "options": ["stream", "sea", "lake"], "correct": 0},
            {"q": "A __ is a large area of water.", "options": ["lake", "river", "stream"], "correct": 0},
            {"q": "A __ is a large area of sand.", "options": ["desert", "forest", "sea"], "correct": 0},
            {"q": "A __ is a large area of grass.", "options": ["field", "forest", "desert"], "correct": 0},
            {"q": "A __ is a large area of trees.", "options": ["forest", "field", "desert"], "correct": 0},
            {"q": "A __ is a large area of water.", "options": ["ocean", "river", "stream"], "correct": 0},
            {"q": "A __ is a small hill.", "options": ["hill", "mountain", "field"], "correct": 0},
            {"q": "A __ is a large hill.", "options": ["mountain", "field", "forest"], "correct": 0},
            {"q": "A __ is a large area of water.", "options": ["sea", "river", "lake"], "correct": 0},
            {"q": "A __ is a small area of water.", "options": ["lake", "sea", "ocean"], "correct": 0},
            {"q": "A __ is a large area of land.", "options": ["island", "sea", "river"], "correct": 0},
            {"q": "A __ is a large area of water.", "options": ["river", "field", "forest"], "correct": 0},
            {"q": "A __ is a large area of trees.", "options": ["forest", "river", "lake"], "correct": 0},
            {"q": "A __ is a large area of grass.", "options": ["field", "forest", "sea"], "correct": 0},
            {"q": "A __ is a large area of sand.", "options": ["desert", "forest", "sea"], "correct": 0},
        ]
    },
    "hobby": {
        "name": "25. Hobby",
        "questions": [
            {"q": "I like __ books.", "options": ["reading", "read", "reads"], "correct": 0},
            {"q": "I like __ music.", "options": ["listening to", "listen", "listens"], "correct": 0},
            {"q": "I like __ TV.", "options": ["watching", "watch", "watches"], "correct": 0},
            {"q": "I like __ football.", "options": ["playing", "play", "plays"], "correct": 0},
            {"q": "I like __ pictures.", "options": ["drawing", "draw", "draws"], "correct": 0},
            {"q": "I like __ songs.", "options": ["singing", "sing", "sings"], "correct": 0},
            {"q": "I like __ in the park.", "options": ["walking", "walk", "walks"], "correct": 0},
            {"q": "I like __ in the sea.", "options": ["swimming", "swim", "swims"], "correct": 0},
            {"q": "I like __ photos.", "options": ["taking", "take", "takes"], "correct": 0},
            {"q": "I like __ games.", "options": ["playing", "play", "plays"], "correct": 0},
            {"q": "I like __ stories.", "options": ["reading", "read", "reads"], "correct": 0},
            {"q": "I like __ to music.", "options": ["listening", "listen", "listens"], "correct": 0},
            {"q": "I like __ films.", "options": ["watching", "watch", "watches"], "correct": 0},
            {"q": "I like __ tennis.", "options": ["playing", "play", "plays"], "correct": 0},
            {"q": "I like __ pictures.", "options": ["painting", "paint", "paints"], "correct": 0},
            {"q": "I like __ songs.", "options": ["singing", "sing", "sings"], "correct": 0},
            {"q": "I like __ in the mountains.", "options": ["hiking", "hike", "hikes"], "correct": 0},
            {"q": "I like __ in the lake.", "options": ["swimming", "swim", "swims"], "correct": 0},
            {"q": "I like __ photos.", "options": ["taking", "take", "takes"], "correct": 0},
            {"q": "I like __ chess.", "options": ["playing", "play", "plays"], "correct": 0},
            {"q": "I like __ books.", "options": ["reading", "read", "reads"], "correct": 0},
            {"q": "I like __ music.", "options": ["listening to", "listen", "listens"], "correct": 0},
            {"q": "I like __ TV.", "options": ["watching", "watch", "watches"], "correct": 0},
            {"q": "I like __ football.", "options": ["playing", "play", "plays"], "correct": 0},
            {"q": "I like __ pictures.", "options": ["drawing", "draw", "draws"], "correct": 0},
        ]
    },
    "sport": {
        "name": "26. Sport",
        "questions": [
            {"q": "We play __ with a ball.", "options": ["football", "swimming", "running"], "correct": 0},
            {"q": "We play __ with a racket.", "options": ["tennis", "football", "swimming"], "correct": 0},
            {"q": "We play __ with a basket.", "options": ["basketball", "football", "swimming"], "correct": 0},
            {"q": "We swim in the __.", "options": ["pool", "field", "court"], "correct": 0},
            {"q": "We run on the __.", "options": ["track", "pool", "court"], "correct": 0},
            {"q": "We play football on the __.", "options": ["field", "pool", "court"], "correct": 0},
            {"q": "We play tennis on the __.", "options": ["court", "pool", "field"], "correct": 0},
            {"q": "We play basketball on the __.", "options": ["court", "pool", "field"], "correct": 0},
            {"q": "We skate on the __.", "options": ["ice", "field", "pool"], "correct": 0},
            {"q": "We ski on the __.", "options": ["snow", "field", "pool"], "correct": 0},
            {"q": "We ride a __.", "options": ["bicycle", "ball", "racket"], "correct": 0},
            {"q": "We play __ with a ball.", "options": ["football", "swimming", "running"], "correct": 0},
            {"q": "We play __ with a racket.", "options": ["tennis", "football", "swimming"], "correct": 0},
            {"q": "We play __ with a basket.", "options": ["basketball", "football", "swimming"], "correct": 0},
            {"q": "We swim in the __.", "options": ["pool", "field", "court"], "correct": 0},
            {"q": "We run on the __.", "options": ["track", "pool", "court"], "correct": 0},
            {"q": "We play football on the __.", "options": ["field", "pool", "court"], "correct": 0},
            {"q": "We play tennis on the __.", "options": ["court", "pool", "field"], "correct": 0},
            {"q": "We play basketball on the __.", "options": ["court", "pool", "field"], "correct": 0},
            {"q": "We skate on the __.", "options": ["ice", "field", "pool"], "correct": 0},
            {"q": "We ski on the __.", "options": ["snow", "field", "pool"], "correct": 0},
            {"q": "We ride a __.", "options": ["bicycle", "ball", "racket"], "correct": 0},
            {"q": "We play __ with a ball.", "options": ["football", "swimming", "running"], "correct": 0},
            {"q": "We play __ with a racket.", "options": ["tennis", "football", "swimming"], "correct": 0},
            {"q": "We play __ with a basket.", "options": ["basketball", "football", "swimming"], "correct": 0},
        ]
    },
    "time": {
        "name": "27. Time",
        "questions": [
            {"q": "There are __ months in a year.", "options": ["12", "10", "7"], "correct": 0},
            {"q": "There are __ days in a week.", "options": ["7", "12", "30"], "correct": 0},
            {"q": "There are __ hours in a day.", "options": ["24", "12", "60"], "correct": 0},
            {"q": "There are __ minutes in an hour.", "options": ["60", "24", "12"], "correct": 0},
            {"q": "There are __ seconds in a minute.", "options": ["60", "24", "12"], "correct": 0},
            {"q": "There are __ days in a month.", "options": ["30 or 31", "7", "12"], "correct": 0},
            {"q": "January is the __ month.", "options": ["first", "second", "third"], "correct": 0},
            {"q": "February is the __ month.", "options": ["second", "first", "third"], "correct": 0},
            {"q": "March is the __ month.", "options": ["third", "first", "second"], "correct": 0},
            {"q": "December is the __ month.", "options": ["twelfth", "first", "second"], "correct": 0},
            {"q": "Monday is the __ day.", "options": ["first", "second", "third"], "correct": 0},
            {"q": "Tuesday is the __ day.", "options": ["second", "first", "third"], "correct": 0},
            {"q": "Sunday is the __ day.", "options": ["seventh", "first", "second"], "correct": 0},
            {"q": "Morning is __.", "options": ["am", "pm", "noon"], "correct": 0},
            {"q": "Evening is __.", "options": ["pm", "am", "noon"], "correct": 0},
            {"q": "Noon is __.", "options": ["12 pm", "12 am", "6 pm"], "correct": 0},
            {"q": "Midnight is __.", "options": ["12 am", "12 pm", "6 am"], "correct": 0},
            {"q": "There are __ seasons in a year.", "options": ["4", "3", "12"], "correct": 0},
            {"q": "Spring is a __.", "options": ["season", "month", "day"], "correct": 0},
            {"q": "Summer is a __.", "options": ["season", "month", "day"], "correct": 0},
            {"q": "Autumn is a __.", "options": ["season", "month", "day"], "correct": 0},
            {"q": "Winter is a __.", "options": ["season", "month", "day"], "correct": 0},
            {"q": "There are __ months in a year.", "options": ["12", "10", "7"], "correct": 0},
            {"q": "There are __ days in a week.", "options": ["7", "12", "30"], "correct": 0},
            {"q": "There are __ hours in a day.", "options": ["24", "12", "60"], "correct": 0},
        ]
    },
    "weather": {
        "name": "28. Weather",
        "questions": [
            {"q": "It is __ today. (sun)", "options": ["sunny", "rainy", "snowy"], "correct": 0},
            {"q": "It is __ today. (rain)", "options": ["rainy", "sunny", "snowy"], "correct": 0},
            {"q": "It is __ today. (snow)", "options": ["snowy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (wind)", "options": ["windy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (cloud)", "options": ["cloudy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (fog)", "options": ["foggy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (storm)", "options": ["stormy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (ice)", "options": ["icy", "sunny", "rainy"], "correct": 0},
            {"q": "It is __ today. (hot)", "options": ["hot", "cold", "warm"], "correct": 0},
            {"q": "It is __ today. (cold)", "options": ["cold", "hot", "warm"], "correct": 0},
            {"q": "It is __ today. (warm)", "options": ["warm", "cold", "hot"], "correct": 0},
            {"q": "It is __ today. (cool)", "options": ["cool", "hot", "warm"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is sunny", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is rainy", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is snowy", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is windy", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is cloudy", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is foggy", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is hot", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is cold", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is warm", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "What is the weather like?", "options": ["It is cool", "It is Monday", "It is 5 o'clock"], "correct": 0},
            {"q": "It is __ today. (sun)", "options": ["sunny", "rainy", "snowy"], "correct": 0},
            {"q": "It is __ today. (rain)", "options": ["rainy", "sunny", "snowy"], "correct": 0},
            {"q": "It is __ today. (snow)", "options": ["snowy", "sunny", "rainy"], "correct": 0},
        ]
    },
    "library": {
        "name": "29. Library",
        "questions": [
            {"q": "We read books in the __.", "options": ["library", "kitchen", "garden"], "correct": 0},
            {"q": "We borrow books from the __.", "options": ["library", "shop", "market"], "correct": 0},
            {"q": "We buy books from the __.", "options": ["bookshop", "library", "kitchen"], "correct": 0},
            {"q": "We read a __.", "options": ["book", "pen", "bag"], "correct": 0},
            {"q": "We write with a __.", "options": ["pen", "book", "bag"], "correct": 0},
            {"q": "We carry books in a __.", "options": ["bag", "pen", "book"], "correct": 0},
            {"q": "We keep books on a __.", "options": ["shelf", "table", "chair"], "correct": 0},
            {"q": "We write in a __.", "options": ["notebook", "book", "bag"], "correct": 0},
            {"q": "We read a __.", "options": ["book", "pen", "bag"], "correct": 0},
            {"q": "We write with a __.", "options": ["pen", "book", "bag"], "correct": 0},
            {"q": "We carry books in a __.", "options": ["bag", "pen", "book"], "correct": 0},
            {"q": "We keep books on a __.", "options": ["shelf", "table", "chair"], "correct": 0},
            {"q": "We write in a __.", "options": ["notebook", "book", "bag"], "correct": 0},
            {"q": "We read books in the __.", "options": ["library", "kitchen", "garden"], "correct": 0},
            {"q": "We borrow books from the __.", "options": ["library", "shop", "market"], "correct": 0},
            {"q": "We buy books from the __.", "options": ["bookshop", "library", "kitchen"], "correct": 0},
            {"q": "We read a __.", "options": ["book", "pen", "bag"], "correct": 0},
            {"q": "We write with a __.", "options": ["pen", "book", "bag"], "correct": 0},
            {"q": "We carry books in a __.", "options": ["bag", "pen", "book"], "correct": 0},
            {"q": "We keep books on a __.", "options": ["shelf", "table", "chair"], "correct": 0},
            {"q": "We write in a __.", "options": ["notebook", "book", "bag"], "correct": 0},
            {"q": "We read books in the __.", "options": ["library", "kitchen", "garden"], "correct": 0},
            {"q": "We borrow books from the __.", "options": ["library", "shop", "market"], "correct": 0},
            {"q": "We buy books from the __.", "options": ["bookshop", "library", "kitchen"], "correct": 0},
            {"q": "We read a __.", "options": ["book", "pen", "bag"], "correct": 0},
        ]
    },
    "mixed": {
        "name": "30. Aralash test",
        "questions": [
            {"q": "I __ a pupil.", "options": ["am", "is", "are"], "correct": 0},
            {"q": "__ apple", "options": ["a", "an", "the"], "correct": 1},
            {"q": "She __ to school every day.", "options": ["go", "goes", "going"], "correct": 1},
            {"q": "They __ football now.", "options": ["play", "plays", "are playing"], "correct": 2},
            {"q": "He __ a doctor.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "__ book", "options": ["a", "an", "the"], "correct": 0},
            {"q": "I __ English every day.", "options": ["study", "studies", "studying"], "correct": 0},
            {"q": "She __ TV now.", "options": ["watch", "watches", "is watching"], "correct": 2},
            {"q": "We __ happy today.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "__ orange", "options": ["a", "an", "the"], "correct": 1},
            {"q": "My mother __ dinner.", "options": ["cook", "cooks", "cooking"], "correct": 1},
            {"q": "He __ his homework now.", "options": ["do", "does", "is doing"], "correct": 2},
            {"q": "They __ my friends.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "__ cat", "options": ["a", "an", "the"], "correct": 0},
            {"q": "The cat __ milk.", "options": ["drink", "drinks", "drinking"], "correct": 1},
            {"q": "We __ to the park now.", "options": ["go", "goes", "are going"], "correct": 2},
            {"q": "It __ a red apple.", "options": ["am", "is", "are"], "correct": 1},
            {"q": "__ egg", "options": ["a", "an", "the"], "correct": 1},
            {"q": "You __ very well.", "options": ["sing", "sings", "singing"], "correct": 0},
            {"q": "My mother __ dinner now.", "options": ["cook", "cooks", "is cooking"], "correct": 2},
            {"q": "You __ very kind.", "options": ["am", "is", "are"], "correct": 2},
            {"q": "__ umbrella", "options": ["a", "an", "the"], "correct": 1},
            {"q": "Tom __ his homework.", "options": ["do", "does", "doing"], "correct": 1},
            {"q": "They __ English now.", "options": ["learn", "learns", "are learning"], "correct": 2},
            {"q": "The sun __ hot.", "options": ["am", "is", "are"], "correct": 1},
        ]
    },
}

# ================== GURUH HOLATI ==================
group_state = {}

# ================== KLAVIATURALAR ==================
def topics_kb():
    buttons = []
    for key, topic in TOPICS.items():
        buttons.append([InlineKeyboardButton(text=topic["name"], callback_data=f"topic:{key}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def main_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📚 Mavzularni tanlash", callback_data="show_topics")],
        [InlineKeyboardButton(text="👥 Guruhga qo'shish", callback_data="add_to_group")],
        [InlineKeyboardButton(text="📖 Guruhda test", callback_data="group_test")]
    ])

def ready_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Men tayyorman", callback_data="ready")]
    ])

# ================== /start ==================
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    if message.chat.type == "private":
        await message.answer(
            "👋 Salom! Men <b>Quiz Test Bot</b>man.\n\n"
            "📚 Mavzuni tanlang va testni boshlang:",
            reply_markup=main_menu_kb(),
            parse_mode=ParseMode.HTML
        )
    else:
        await group_test_start(message)

@dp.message(Command("test"))
async def test_command(message: types.Message):
    await group_test_start(message)

# ================== SHAXSIY CHAT ==================
@dp.callback_query(lambda c: c.data == "show_topics")
async def show_topics_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "📚 <b>Mavzuni tanlang:</b>",
        reply_markup=topics_kb(),
        parse_mode=ParseMode.HTML
    )
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("topic:"))
async def topic_selected(callback: types.CallbackQuery):
    topic_key = callback.data.split(":")[1]
    topic = TOPICS.get(topic_key)
    if not topic:
        await callback.answer("Mavzu topilmadi!")
        return
    await callback.message.answer(f"🚀 <b>{topic['name']}</b> boshlandi!")
    await send_question(callback.message.chat.id, topic["questions"], 0)
    await callback.answer()

@dp.callback_query(lambda c: c.data == "add_to_group")
async def add_to_group_handler(callback: types.CallbackQuery):
    bot_username = (await bot.get_me()).username
    link = f"https://t.me/{bot_username}?startgroup=true"
    await callback.message.answer(
        f"👥 <b>Meni guruhga qo'shish uchun:</b>\n\n🔗 {link}",
        parse_mode=ParseMode.HTML,
        disable_web_page_preview=True
    )
    await callback.answer()

@dp.callback_query(lambda c: c.data == "group_test")
async def group_test_handler(callback: types.CallbackQuery):
    await callback.message.answer(
        "📖 Guruhda testni boshlash uchun guruhda <code>/test</code> deb yozing!",
        parse_mode=ParseMode.HTML
    )
    await callback.answer()

# ================== GURUHDA TEST BOSHLASH ==================
async def group_test_start(message: types.Message):
    chat_id = message.chat.id
    if chat_id in group_state and group_state[chat_id].get("is_running"):
        await message.answer("⏳ Test allaqachon boshlangan!")
        return
    group_state[chat_id] = {"ready_users": set(), "is_running": False}
    await message.answer(
        "🎯 <b>TEST BOSHLANISHI!</b>\n\n"
        "Kamida <b>2 kishi</b> <i>«Men tayyorman»</i> tugmasini bosishi kerak.\n"
        "Tayyor bo'lsangiz, pastdagi tugmani bosing 👇",
        reply_markup=ready_kb(),
        parse_mode=ParseMode.HTML
    )

# ================== "MEN TAYYORMAN" ==================
@dp.callback_query(lambda c: c.data == "ready")
async def ready_handler(callback: types.CallbackQuery):
    chat_id = callback.message.chat.id
    user_id = callback.from_user.id
    user_name = callback.from_user.full_name

    if chat_id not in group_state:
        await callback.answer("Avval guruhda /test buyrug'ini bering.", show_alert=True)
        return

    state = group_state[chat_id]
    if state.get("is_running"):
        await callback.answer("Test allaqachon boshlangan!")
        return

    if user_id in state["ready_users"]:
        await callback.answer("Siz allaqachon tayyorsiz! ✅")
        return

    state["ready_users"].add(user_id)
    count = len(state["ready_users"])
    await callback.answer(f"✅ Qabul qilindi! Tayyorlar: {count}/2")

    try:
        await callback.message.edit_text(
            f"🎯 <b>TEST BOSHLANISHI!</b>\n\n"
            f"Tayyorlar: <b>{count}/2</b>\n"
            f"Oxirgi qo'shilgan: {user_name}",
            reply_markup=ready_kb(),
            parse_mode=ParseMode.HTML
        )
    except Exception:
        pass

    if count >= 2:
        state["is_running"] = True
        await start_countdown(chat_id, callback.message.message_id)

# ================== 10 SEKUNDLIK SANOQ ==================
async def start_countdown(chat_id, message_id):
    for i in range(10, -1, -1):
        try:
            await bot.edit_message_text(
                chat_id=chat_id,
                message_id=message_id,
                text=f"⏱ <b>Test {i} soniyadan keyin boshlanadi!</b>\n\n"
                     f"Tayyorlaning... 🚀",
                parse_mode=ParseMode.HTML
            )
        except Exception:
            pass
        if i > 0:
            await asyncio.sleep(1)

    await bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text="🚀 <b>TEST BOSHLANDI!</b>",
        parse_mode=ParseMode.HTML
    )

    await asyncio.sleep(1)
    await send_question(chat_id, TOPICS["present_simple"]["questions"], 0)

# ================== SAVOL YUBORISH + 10 SEKUNDLIK SANOQ ==================
async def send_question(chat_id, questions, idx):
    if idx >= len(questions):
        await bot.send_message(
            chat_id,
            "🎉 <b>Barcha savollar tugadi!</b>\n\nRahmat!",
            parse_mode=ParseMode.HTML
        )
        group_state.pop(chat_id, None)
        return

    q = questions[idx]

    await bot.send_poll(
        chat_id=chat_id,
        question=f"[{idx+1}/{len(questions)}] {q['q']}",
        options=q["options"],
        type="quiz",
        correct_option_id=q["correct"],
        is_anonymous=False,
        explanation=None
    )

    countdown_msg = await bot.send_message(
        chat_id,
        "⏳ <b>Keyingi savolgacha: 10 soniya</b>",
        parse_mode=ParseMode.HTML
    )

    for sec in range(9, -1, -1):
        await asyncio.sleep(1)
        try:
            await bot.edit_message_text(
                chat_id=chat_id,
                message_id=countdown_msg.message_id,
                text=f"⏳ <b>Keyingi savolgacha: {sec} soniya</b>",
                parse_mode=ParseMode.HTML
            )
        except Exception:
            pass

    try:
        await bot.edit_message_text(
            chat_id=chat_id,
            message_id=countdown_msg.message_id,
            text="⌛ <b>Vaqt tugadi! Keyingi savol...</b>",
            parse_mode=ParseMode.HTML
        )
    except Exception:
        pass

    await asyncio.sleep(1)
    await send_question(chat_id, questions, idx + 1)

# ================== RENDER UCHUN WEB SERVER ==================
from aiohttp import web
import os

async def health(request):
    return web.Response(text="Bot ishlayapti!")

async def start_web():
    app = web.Application()
    app.router.add_get("/", health)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"Web server {port}-portda ishga tushdi")

# ================== ISHGA TUSHIRISH ==================
async def main():
    print("Bot ishga tushdi...")
    asyncio.create_task(start_web())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
