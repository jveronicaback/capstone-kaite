# backend/routes/lessons.py
from fastapi import APIRouter
from typing import List, Dict, Any

router = APIRouter(prefix="/lessons", tags=["lessons"])

# ============================================================================
# COMPLETE LESSON DATA
# ============================================================================

LESSONS = {
    "What is AI?": {
        "content": """Artificial Intelligence (AI) is computer software that can learn from data and make decisions, kind of like how you learn from experience. When you're learning to recognize your friends' faces, your brain learns patterns. Similarly, AI programs can be trained to recognize patterns in data. AI isn't magical or conscious—it's a tool created by humans. AI systems work by looking at many examples and finding patterns. For instance, email spam filters use AI to learn what spam looks like by studying thousands of spam emails. After learning these patterns, the filter can predict whether a new email is spam or not. You already use AI every day! When YouTube recommends videos you might like, when your phone's camera recognizes your face to unlock it, or when you use voice assistants like Siri—that's AI at work. These systems all learned from massive amounts of data to become good at their specific tasks.""",
        "questions": [
            {
                "type": "multiple_choice",
                "question": "What is artificial intelligence?",
                "options": [
                    "Computer software that can learn from data and make decisions",
                    "A computer that thinks exactly like a human brain",
                    "A magical power that computers have",
                    "Technology that doesn't exist yet",
                ],
                "correct": 0,
                "explanation": "AI is software that learns patterns from data, not magic or a replica of human thinking.",
                "hints": ["Think about how AI learns from examples..."],
                "acceptableKeywords": [
                    "learn",
                    "data",
                    "pattern",
                    "software",
                    "decision",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "Which of these is an example of AI you might use?",
                "options": [
                    "A basic calculator",
                    "YouTube recommending videos for you",
                    "A light bulb turning on",
                    "A book you read",
                ],
                "correct": 1,
                "explanation": "YouTube's recommendation system uses AI to learn what videos you might enjoy based on your history.",
                "hints": ["Which one needs to learn your preferences?"],
                "acceptableKeywords": [
                    "youtube",
                    "recommend",
                    "learn",
                    "preference",
                    "video",
                ],
            },
            {
                "type": "short_answer",
                "question": "Name one AI system you use or see in your daily life and explain what it does.",
                "explanation": "Great observation! AI is everywhere in our daily lives.",
                "hints": ["Think about your phone, social media, or entertainment..."],
                "acceptableKeywords": [
                    "phone",
                    "face",
                    "siri",
                    "alexa",
                    "netflix",
                    "youtube",
                    "game",
                    "recommend",
                    "recognize",
                    "predict",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "How does AI learn to recognize patterns?",
                "options": [
                    "By looking at lots of examples and finding common features",
                    "By reading books and getting smarter",
                    "By asking humans to teach it",
                    "AI can't actually learn anything",
                ],
                "correct": 0,
                "explanation": "AI learns by analyzing patterns in data from many examples, similar to how you learn.",
                "hints": ["Think about the spam filter example mentioned earlier..."],
                "acceptableKeywords": [
                    "example",
                    "pattern",
                    "feature",
                    "data",
                    "learn",
                    "analyze",
                ],
            },
            {
                "type": "reasoning",
                "question": "A school wants to use AI to recommend books to students. What kind of data would the AI need to learn from?",
                "explanation": "AI needs data about past behavior to make good recommendations. Just like Netflix learns from what you watched!",
                "hints": [
                    "What would help the AI understand what kinds of books you enjoy?"
                ],
                "acceptableKeywords": [
                    "books",
                    "reading",
                    "history",
                    "preferences",
                    "past",
                    "choose",
                    "like",
                    "similar",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "True or False: AI is conscious and has feelings like humans do.",
                "options": [
                    "True - AI is alive and thinking",
                    "False - AI is a tool created by humans to solve problems",
                ],
                "correct": 1,
                "explanation": "AI is technology created by humans. It doesn't have consciousness or feelings—it just follows patterns it learned from data.",
                "hints": [
                    "Is your calculator conscious? AI works similarly, just more complex."
                ],
                "acceptableKeywords": [
                    "tool",
                    "technology",
                    "human",
                    "conscious",
                    "feeling",
                ],
            },
        ],
    },
    "Training Data": {
        "content": """Training data is the collection of examples that AI systems learn from. Think of it like studying for a test—the more good study materials you have, the better prepared you are. AI works the same way: the quality and quantity of training data directly affects how well the AI performs. For example, imagine teaching a computer to recognize cats. You'd show it thousands of pictures labeled 'cat' or 'not cat.' The computer looks at all these examples, finds patterns (like whiskers, pointy ears, four legs), and learns what a cat looks like. After training, when you show it a new cat picture it has never seen before, it can usually identify it correctly. However, training data has a big responsibility: if the data is biased, incomplete, or poor quality, the AI will learn bad patterns. For instance, if all your cat training pictures show only orange cats, the AI might struggle to recognize black cats! This is why data scientists are very careful about choosing good, representative training data.""",
        "questions": [
            {
                "type": "multiple_choice",
                "question": "What is training data?",
                "options": [
                    "Data that teaches an AI system to recognize patterns",
                    "Instructions written in computer code",
                    "Information stored in a database",
                    "Data that an AI creates on its own",
                ],
                "correct": 0,
                "explanation": "Training data is the collection of examples that an AI learns from to recognize patterns.",
                "hints": ["Think about the cat recognition example..."],
                "acceptableKeywords": [
                    "data",
                    "teach",
                    "learn",
                    "example",
                    "pattern",
                    "train",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "If you want to teach an AI to recognize dogs, what should you do?",
                "options": [
                    "Show it 100 random pictures of anything",
                    "Show it thousands of pictures labeled as 'dog' or 'not dog'",
                    "Tell the computer rules about what makes a dog",
                    "Let the AI figure it out without any examples",
                ],
                "correct": 1,
                "explanation": "AI learns best from many labeled examples, so you'd show it thousands of dog and non-dog pictures.",
                "hints": ["AI learns from examples, not rules..."],
                "acceptableKeywords": [
                    "thousand",
                    "picture",
                    "label",
                    "example",
                    "dog",
                    "not dog",
                ],
            },
            {
                "type": "short_answer",
                "question": "What could go wrong if your training data only included cats of one color?",
                "explanation": "This is a great observation! Limited training data can lead to AI making mistakes.",
                "hints": ["What if the AI only saw orange cats?"],
                "acceptableKeywords": [
                    "recognize",
                    "learn",
                    "color",
                    "black",
                    "white",
                    "miss",
                    "fail",
                    "variety",
                    "different",
                ],
            },
            {
                "type": "reasoning",
                "question": "A hospital wants to use AI to help detect diseases in medical images. Why is having diverse, high-quality training data important?",
                "explanation": "Different patients have different body types, ages, and conditions. Diverse training data helps AI make fair and accurate diagnoses for everyone.",
                "hints": ["Think about who the AI needs to help..."],
                "acceptableKeywords": [
                    "different",
                    "people",
                    "diverse",
                    "accurate",
                    "fair",
                    "pattern",
                    "sick",
                    "healthy",
                    "patient",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "More training data is always better for AI. True or False?",
                "options": [
                    "True - more data always makes AI smarter",
                    "False - quality of data matters more than quantity; bad data can hurt AI's performance",
                ],
                "correct": 1,
                "explanation": "Quality matters! A smaller set of good, clean, representative data is better than a large set of messy or biased data.",
                "hints": [
                    "Is 1000 pictures of only orange cats better than 100 pictures of many colors?"
                ],
                "acceptableKeywords": [
                    "quality",
                    "data",
                    "better",
                    "good",
                    "bad",
                    "clean",
                    "messy",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "What is this called when training data includes examples representing all groups? (e.g., different ages, genders, ethnicities)",
                "options": [
                    "Balanced data",
                    "Diverse data",
                    "Representative data",
                    "All of the above",
                ],
                "correct": 3,
                "explanation": "All of these terms describe training data that fairly represents different groups in the real world.",
                "hints": ["Think about fairness..."],
                "acceptableKeywords": [
                    "balance",
                    "diverse",
                    "representative",
                    "group",
                    "fair",
                ],
            },
        ],
    },
    "Bias & Fairness": {
        "content": """Bias in AI happens when a system makes unfair decisions because of its training data or design. Just like humans can have biases, AI systems can too—except AI's biases can affect thousands of people instantly! Bias often comes from training data that doesn't represent everyone fairly. For example, if a facial recognition AI was trained mostly on light-skinned faces, it might not recognize dark-skinned faces as well. This isn't because the AI is intentionally mean—it's because the training data was biased. Similarly, if a job-screening AI learns from historical hiring data where certain groups were hired more often, it might unfairly discriminate against other groups in the future. Fairness in AI means designing systems that treat all people equally and justly, regardless of their background. Data scientists work hard to identify biases, use balanced training data, and test their AI systems on different groups to make sure they're fair. This is crucial because biased AI can reinforce real-world inequalities and hurt real people.""",
        "questions": [
            {
                "type": "multiple_choice",
                "question": "What is bias in AI?",
                "options": [
                    "When an AI system learns preferences from data",
                    "When an AI makes unfair decisions because of biased training data or design",
                    "When an AI is very accurate",
                    "When an AI learns quickly",
                ],
                "correct": 1,
                "explanation": "Bias in AI occurs when the system makes unfair or discriminatory decisions, usually due to problems in its training data or design.",
                "hints": ["Think about unfair treatment..."],
                "acceptableKeywords": [
                    "bias",
                    "unfair",
                    "discrimination",
                    "data",
                    "design",
                    "decision",
                ],
            },
            {
                "type": "short_answer",
                "question": "Give an example of how biased training data could create a biased AI system.",
                "explanation": "Great thinking! Biased training data is a major source of AI bias in the real world.",
                "hints": [
                    "Think about who or what types of data were used to train the AI..."
                ],
                "acceptableKeywords": [
                    "data",
                    "example",
                    "faces",
                    "hiring",
                    "gender",
                    "skin",
                    "race",
                    "age",
                    "unfair",
                    "trained",
                ],
            },
            {
                "type": "reasoning",
                "question": "An AI system is used to recommend who should get loans at a bank. The training data was from a time when the bank discriminated against certain groups. What could happen?",
                "explanation": "This is a real problem! AI can unintentionally learn and repeat past discrimination. This is why we must be very careful with training data.",
                "hints": [
                    "If the historical data was biased against a group, what would the AI learn?"
                ],
                "acceptableKeywords": [
                    "discriminate",
                    "unfair",
                    "same",
                    "repeat",
                    "bias",
                    "group",
                    "past",
                    "perpetuate",
                    "loan",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "How can data scientists reduce bias in AI systems?",
                "options": [
                    "Use bigger datasets, even if they're biased",
                    "Create balanced training data, test on diverse groups, and audit for unfairness",
                    "Let AI make decisions without human review",
                    "Bias is unavoidable, so there's nothing to do",
                ],
                "correct": 1,
                "explanation": "Data scientists can combat bias by using balanced data, testing across different groups, and regularly auditing their systems.",
                "hints": ["What would you do to make sure data is fair?"],
                "acceptableKeywords": [
                    "balance",
                    "data",
                    "test",
                    "diverse",
                    "group",
                    "audit",
                    "fair",
                ],
            },
            {
                "type": "multiple_choice",
                "question": "Why is fairness in AI important?",
                "options": [
                    "It makes AI faster",
                    "It's required by the government",
                    "Biased AI can hurt real people and reinforce unfair inequalities in society",
                    "It makes AI easier to program",
                ],
                "correct": 2,
                "explanation": "Fairness matters because AI decisions affect real people's lives. Biased systems can discriminate and worsen existing inequalities.",
                "hints": ["Think about the impact on people..."],
                "acceptableKeywords": [
                    "fair",
                    "hurt",
                    "people",
                    "unfair",
                    "inequality",
                    "bias",
                    "discriminate",
                ],
            },
            {
                "type": "short_answer",
                "question": "If you discovered that an AI system used at your school was biased against a certain group of students, what would you do?",
                "explanation": "Speaking up about bias is important! You would inform teachers, administrators, or other responsible people who can take action.",
                "hints": ["Who would you tell about this problem?"],
                "acceptableKeywords": [
                    "tell",
                    "report",
                    "fix",
                    "change",
                    "remove",
                    "investigate",
                    "audit",
                    "teacher",
                    "principal",
                    "responsible",
                ],
            },
        ],
    },
}

# ============================================================================
# API ENDPOINTS
# ============================================================================


@router.get("/topics")
def get_topics() -> List[str]:
    """Get list of available topics"""
    return list(LESSONS.keys())


@router.get("/{topic_name}")
def get_lesson(topic_name: str) -> Dict[str, Any]:
    """Get lesson content and questions for a topic"""
    if topic_name not in LESSONS:
        return {
            "error": f"Topic '{topic_name}' not found",
            "available_topics": list(LESSONS.keys()),
        }

    lesson = LESSONS[topic_name]
    return {
        "topic": topic_name,
        "content": lesson["content"],
        "question_count": len(lesson["questions"]),
        "questions": [
            {
                "index": idx,
                "type": q["type"],
                "question": q["question"],
                "options": q.get("options", None),  # None for open-ended
                "acceptableKeywords": q.get("acceptableKeywords", []),
            }
            for idx, q in enumerate(lesson["questions"])
        ],
    }


@router.get("/{topic_name}/question/{question_index}")
def get_question(topic_name: str, question_index: int) -> Dict[str, Any]:
    """Get a specific question from a lesson"""
    if topic_name not in LESSONS:
        return {"error": f"Topic '{topic_name}' not found"}

    lesson = LESSONS[topic_name]
    if question_index >= len(lesson["questions"]):
        return {"error": "Question index out of range"}

    question = lesson["questions"][question_index]
    return {
        "topic": topic_name,
        "index": question_index,
        "type": question["type"],
        "question": question["question"],
        "options": question.get("options", None),
        "acceptableKeywords": question.get("acceptableKeywords", []),
        "explanation": question.get("explanation", ""),
        "hints": question.get("hints", []),
    }
