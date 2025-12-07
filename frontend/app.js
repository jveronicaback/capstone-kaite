// ============================================================================
// KAITE – FRONTEND LOGIC (CLEANED)
// ============================================================================

// ------------------------ LESSON DATA (FRONTEND) ----------------------------
// Each topic has questions with an internal "level" (1, 2, 3).
// You now get 6 questions per topic.

const LESSONS = {
  "What is AI?": {
    title: "What is AI?",
    overview:
      "Artificial Intelligence (AI) is about computers and systems that can learn from data and make smart decisions. Instead of being told every single rule, AI learns from examples, patterns, and feedback.",
    keyPoints: [
      "AI helps computers make decisions using data.",
      "AI powers tools like voice assistants, recommendation systems, and navigation apps.",
      "AI systems learn from examples instead of hard-coded instructions."
    ],
    questions: [
      // Level 1 (basic understanding)
      {
        id: 1,
        level: 1,
        type: "multiple_choice",
        question: "Which is the *best* description of Artificial Intelligence?",
        options: [
          "Any computer program written in Python.",
          "A system that can learn from data and make decisions.",
          "A regular calculator that does addition and subtraction.",
          "A robot that always follows a fixed script."
        ],
        correctIndex: 1,
        explanation:
          "AI is about systems that can learn from data and make decisions, not just follow fixed rules.",
        hints: ["Think about learning and making decisions, not just doing math."]
      },
      {
        id: 2,
        level: 1,
        type: "short_text",
        question: "Name one example of AI you might use in daily life.",
        keywords: [
          "google maps",
          "maps",
          "siri",
          "alexa",
          "voice assistant",
          "netflix",
          "youtube",
          "recommendation",
          "spotify"
        ],
        explanation:
          "Many apps use AI: voice assistants (Siri/Alexa), recommendations (YouTube/Netflix/Spotify), or navigation (Google Maps).",
        hints: ["Think of apps that 'suggest', 'listen', or 'guide' you."]
      },
      // Level 2 (slightly deeper)
      {
        id: 3,
        level: 2,
        type: "multiple_choice",
        question: "Why does AI need data?",
        options: [
          "Because data makes the internet faster.",
          "Because AI systems learn patterns from data.",
          "Because programmers don’t want to write code.",
          "Because data is only used for decoration."
        ],
        correctIndex: 1,
        explanation:
          "AI learns patterns from data. Without data, it cannot learn or improve its predictions.",
        hints: ["Think about 'learning from examples'."]
      },
      {
        id: 4,
        level: 2,
        type: "short_text",
        question:
          "In your own words, why is feedback (like correct/incorrect labels) helpful for AI models?",
        keywords: [
          "learn",
          "improve",
          "correct",
          "error",
          "mistake",
          "train",
          "training",
          "adjust"
        ],
        explanation:
          "Feedback tells the AI when it is right or wrong. This helps it adjust and improve its future predictions.",
        hints: ["Think about how you learn from mistakes and corrections."]
      },
      // Level 3 (reasoning + application)
      {
        id: 5,
        level: 3,
        type: "multiple_choice",
        question:
          "You build an AI that guesses if a message is spam. What is the *most important* thing to make it learn well?",
        options: [
          "Use as few messages as possible to save time.",
          "Use many labeled examples of both spam and not-spam messages.",
          "Only use messages from one friend you trust.",
          "Only feed it messages that are clearly spam."
        ],
        correctIndex: 1,
        explanation:
          "The model needs many labeled examples of both classes (spam and not-spam) to learn to distinguish them well.",
        hints: ["Balanced, labeled examples of each type are important."]
      },
      {
        id: 6,
        level: 3,
        type: "short_text",
        question:
          "Imagine an AI that helps recommend homework exercises. What is *one* thing it could look at to adapt to a student?",
        keywords: [
          "score",
          "time",
          "mistake",
          "difficulty",
          "past answers",
          "progress",
          "performance"
        ],
        explanation:
          "Adaptive systems can look at things like past scores, which questions were missed, and how long the student took to answer.",
        hints: ["Think about what reveals student understanding over time."]
      }
    ]
  },

  "Bias & Fairness": {
    title: "Bias & Fairness in AI",
    overview:
      "Bias in AI happens when a system gives unfair results to certain groups of people. This can happen because of the data it was trained on or how it was designed. Fair AI aims to give similar, just outcomes to similar people.",
    keyPoints: [
      "Bias often comes from biased or unbalanced training data.",
      "Fairness means similar people should be treated in similar ways.",
      "Testing and audits help find and reduce bias in AI systems."
    ],
    questions: [
      // Level 1
      {
        id: 1,
        level: 1,
        type: "short_text",
        question: "In your own words, what is 'bias' in AI?",
        keywords: [
          "unfair",
          "discriminate",
          "discrimination",
          "treat",
          "unequal",
          "groups",
          "biased data"
        ],
        explanation:
          "Bias in AI is when the system makes unfair or unequal decisions about people or groups, often because the training data itself was biased.",
        hints: ["Think about one group getting worse results than another group for no good reason."]
      },
      {
        id: 2,
        level: 1,
        type: "multiple_choice",
        question:
          "Which situation is an example of bias in an AI hiring tool?",
        options: [
          "It randomly picks candidates from all applications.",
          "It always chooses candidates with the highest test scores.",
          "It rejects most applications from women even when they are qualified.",
          "It asks all candidates the same questions."
        ],
        correctIndex: 2,
        explanation:
          "Rejecting most qualified women is an example of gender bias in the AI system.",
        hints: ["Look for unfair treatment of a particular group."]
      },
      // Level 2
      {
        id: 3,
        level: 2,
        type: "multiple_choice",
        question: "How can developers reduce bias in AI systems?",
        options: [
          "Use only historical data and never review it.",
          "Include diverse training data and test the system regularly.",
          "Ignore any unfair results.",
          "Avoid using any data that contains people."
        ],
        correctIndex: 1,
        explanation:
          "Diverse training data and regular testing help reveal and reduce unfair patterns in AI.",
        hints: ["Diversity + testing = better fairness."]
      },
      {
        id: 4,
        level: 2,
        type: "short_text",
        question:
          "Give one reason why using only past hiring data can create biased AI.",
        keywords: [
          "past",
          "history",
          "historical",
          "unfair",
          "pattern",
          "discrimination",
          "already",
          "biased"
        ],
        explanation:
          "If past hiring was biased, training only on that history will teach the AI to repeat the same unfair patterns.",
        hints: ["Think about 'learning from past unfair decisions'."]
      },
      // Level 3
      {
        id: 5,
        level: 3,
        type: "multiple_choice",
        question:
          "A face-recognition AI works very well on lighter skin tones but fails often on darker skin tones. What is most likely wrong?",
        options: [
          "The AI model is too large.",
          "The AI saw fewer darker-skin faces in training data.",
          "The AI uses too many GPUs.",
          "The AI was tested too many times."
        ],
        correctIndex: 1,
        explanation:
          "If the model was trained mostly on lighter-skin faces, it will usually perform worse on under-represented groups.",
        hints: ["Representation in the training data is key."]
      },
      {
        id: 6,
        level: 3,
        type: "short_text",
        question:
          "Name one thing a team can do to check if their AI system is fair.",
        keywords: [
          "audit",
          "test",
          "evaluate",
          "different groups",
          "compare",
          "metrics",
          "fairness",
          "bias test"
        ],
        explanation:
          "Teams can run fairness audits, test performance separately on different groups, and compare outcomes using fairness metrics.",
        hints: ["Think of checking results across different groups of people."]
      }
    ]
  }
};

// ----------------------------- GLOBAL STATE ---------------------------------

const app = {
  student: {
    name: "",
    age: null,
    level: "Beginner" // pre-screen will update this
  },
  currentTopicKey: null,
  currentLesson: null,
  currentQuestionIndex: 0,
  answers: [], // {questionId, level, status, score}
  totals: {
    correct: 0,
    partial: 0,
    incorrect: 0
  }
};

const $ = (id) => document.getElementById(id);

// ============================================================================
// INIT
// ============================================================================

document.addEventListener("DOMContentLoaded", () => {
  wireEvents();
  renderTopics();
  showScreen("welcomeScreen");
});

// ============================================================================
// WIRING EVENTS
// ============================================================================

function wireEvents() {
  // Student form
  const studentForm = $("studentForm");
  if (studentForm) {
    studentForm.addEventListener("submit", (e) => {
      e.preventDefault();
      handleStudentSubmit();
    });
  }

  // Pre-screen buttons
  const preScreenSubmitBtn = $("preScreenSubmitBtn");
  if (preScreenSubmitBtn) {
    preScreenSubmitBtn.onclick = handlePreScreenSubmit;
  }
  const preScreenContinueBtn = $("preScreenContinueBtn");
  if (preScreenContinueBtn) {
    preScreenContinueBtn.onclick = () => showScreen("topicScreen");
  }

  // Back to topics from lesson
  const backToTopicsBtn = $("backToTopicsBtn");
  if (backToTopicsBtn) {
    backToTopicsBtn.onclick = () => showScreen("topicScreen");
  }

  // Start questions from lesson
  const startQuestionsBtn = $("startQuestionsBtn");
  if (startQuestionsBtn) {
    startQuestionsBtn.onclick = () => {
      app.currentQuestionIndex = 0;
      app.answers = [];
      app.totals = { correct: 0, partial: 0, incorrect: 0 };
      showQuestion(0);
    };
  }

  // Submit answer
  const submitBtn = $("submitAnswerBtn");
  if (submitBtn) {
    submitBtn.onclick = handleSubmitAnswer;
  }

  // Back to lesson from questions
  const backToLessonBtn = $("backToLessonBtn");
  if (backToLessonBtn) {
    backToLessonBtn.onclick = () => showScreen("lessonScreen");
  }

  // Next question from feedback
  const nextBtn = $("nextQuestionBtn");
  if (nextBtn) {
    nextBtn.onclick = handleNextQuestion;
  }

  // Summary back home
  const backHomeBtn = $("backToHomeBtn");
  if (backHomeBtn) {
    backHomeBtn.onclick = () => showScreen("welcomeScreen");
  }

  // Teacher login button
  const teacherBtn = $("teacherBtn");
  if (teacherBtn) {
    teacherBtn.onclick = () => {
      $("teacherPasswordInput").value = "";
      $("teacherError").textContent = "";
      $("teacherModal").style.display = "flex";
    };
  }

  // Close teacher modal
  const closeTeacherModalBtn = $("closeTeacherModalBtn");
  if (closeTeacherModalBtn) {
    closeTeacherModalBtn.onclick = () => {
      $("teacherModal").style.display = "none";
    };
  }

  // Teacher login form
  const teacherLoginForm = $("teacherLoginForm");
  if (teacherLoginForm) {
    teacherLoginForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      await handleTeacherLogin();
    });
  }
}

// ============================================================================
// SCREEN MANAGEMENT
// ============================================================================

function showScreen(id) {
  document.querySelectorAll(".screen").forEach((el) => {
    el.style.display = el.id === id ? "block" : "none";
  });

  // update header label
  const label = $("currentStudentLabel");
  if (label) {
    label.textContent = app.student.name ? `Student: ${app.student.name}` : "";
  }
}

// ============================================================================
// STUDENT INFO + PRE-SCREEN
// ============================================================================

function handleStudentSubmit() {
  const nameInput = $("studentNameInput");
  const ageInput = $("studentAgeInput");

  const name = nameInput.value.trim();
  const ageVal = ageInput.value ? parseInt(ageInput.value, 10) : null;

  if (!name) {
    alert("Please enter your name.");
    return;
  }

  app.student.name = name;
  app.student.age = ageVal;
  app.student.level = "Beginner"; // default before pre-screen

  $("welcomeStudentName").textContent = name;

  // Best-effort call to backend to register (without blocking UI)
  registerStudentBackend().catch(() => {});

  // Go to Pre-screen instead of directly to topics
  showScreen("preScreenScreen");
}

function handlePreScreenSubmit() {
  const q1 = document.querySelector('input[name="ps_q1"]:checked');
  const q2 = document.querySelector('input[name="ps_q2"]:checked');
  const q3 = document.querySelector('input[name="ps_q3"]:checked');

  if (!q1 || !q2 || !q3) {
    alert("Please answer all three questions before continuing.");
    return;
  }

  const total =
    Number(q1.value || 0) +
    Number(q2.value || 0) +
    Number(q3.value || 0);

  let level = "Beginner";
  if (total >= 7) {
    level = "Advanced";
  } else if (total >= 4) {
    level = "Intermediate";
  }

  app.student.level = level;

  const resultEl = $("preScreenResult");
  if (resultEl) {
    resultEl.textContent =
      `Based on your answers, KAITE thinks you are at a ${level} level. ` +
      `Each topic will adapt to your performance and help you progress.`;
  }

  const continueBtn = $("preScreenContinueBtn");
  if (continueBtn) {
    continueBtn.style.display = "inline-block";
  }

  // Optional: update level on backend if such an endpoint exists (ignored if not)
  updateStudentLevelBackend(level).catch(() => {});
}

async function registerStudentBackend() {
  try {
    await fetch("http://localhost:8000/students/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: app.student.name,
        age: app.student.age ?? 0,
        level: app.student.level
      })
    });
  } catch (err) {
    console.warn("Backend student registration failed (ignored):", err.message);
  }
}

async function updateStudentLevelBackend(level) {
  try {
    // Only call if your backend has such an endpoint; failures are safely ignored.
    await fetch("http://localhost:8000/students/update-level", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: app.student.name,
        level
      })
    });
  } catch (err) {
    console.warn("Backend level update failed (ignored):", err.message);
  }
}

// ============================================================================
// TOPICS & LESSON
// ============================================================================

function renderTopics() {
  const container = $("topicsGrid");
  if (!container) return;

  container.innerHTML = "";

  Object.keys(LESSONS).forEach((key) => {
    const lesson = LESSONS[key];

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "topic-card";
    btn.innerHTML = `
      <h3>${escapeHtml(lesson.title)}</h3>
      <p class="topic-level">Adaptive levels inside this topic</p>
      <p class="topic-description">
        ${escapeHtml(lesson.overview.slice(0, 120))}…
      </p>
    `;
    btn.onclick = () => startLesson(key);
    container.appendChild(btn);
  });
}

function startLesson(topicKey) {
  const lesson = LESSONS[topicKey];
  if (!lesson) {
    alert("Lesson not found.");
    return;
  }

  app.currentTopicKey = topicKey;
  app.currentLesson = lesson;
  app.currentQuestionIndex = 0;
  app.answers = [];
  app.totals = { correct: 0, partial: 0, incorrect: 0 };

  $("lessonTitle").textContent = lesson.title;
  $("lessonLevel").textContent = `Your current level: ${app.student.level}`;
  $("lessonBody").innerHTML = `
    <p>${escapeHtml(lesson.overview)}</p>
    <ul>
      ${lesson.keyPoints.map((p) => `<li>${escapeHtml(p)}</li>`).join("")}
    </ul>
  `;

  showScreen("lessonScreen");
}

// ============================================================================
// QUESTIONS
// ============================================================================

function showQuestion(index) {
  const lesson = app.currentLesson;
  if (!lesson) {
    alert("No active lesson.");
    return;
  }

  const questions = lesson.questions;
  if (index < 0 || index >= questions.length) {
    console.error("Bad question index", index);
    return;
  }

  app.currentQuestionIndex = index;
  const q = questions[index];

  $("questionNumber").textContent = `Question ${index + 1} of ${questions.length} (Level ${q.level})`;
  $("questionText").textContent = q.question;

  const mcqContainer = $("optionsContainer");
  const answerText = $("answerText");
  const reasoningText = $("reasoningText");

  mcqContainer.innerHTML = "";
  answerText.value = "";
  reasoningText.value = "";

  if (q.type === "multiple_choice") {
    mcqContainer.style.display = "block";
    answerText.style.display = "none";
    reasoningText.style.display = "none";

    q.options.forEach((opt, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "mcq-option";
      btn.textContent = opt;
      btn.dataset.index = String(i);
      btn.onclick = () => {
        document
          .querySelectorAll(".mcq-option")
          .forEach((b) => b.classList.remove("mcq-option--selected"));
        btn.classList.add("mcq-option--selected");
      };
      mcqContainer.appendChild(btn);
    });
  } else {
    // short_text / reasoning
    mcqContainer.style.display = "none";
    answerText.style.display = "block";
    reasoningText.style.display = "block";
  }

  $("feedbackContent").innerHTML = "";
  $("nextQuestionBtn").disabled = true;

  showScreen("questionsScreen");
}

// ============================================================================
// ANSWER EVALUATION
// ============================================================================

function handleSubmitAnswer() {
  const lesson = app.currentLesson;
  if (!lesson) return;

  const q = lesson.questions[app.currentQuestionIndex];
  let userAnswer = "";
  let selectedIndex = null;

  if (q.type === "multiple_choice") {
    const selected = document.querySelector(".mcq-option.mcq-option--selected");
    if (!selected) {
      alert("Please choose an option.");
      return;
    }
    selectedIndex = parseInt(selected.dataset.index, 10);
    userAnswer = selected.textContent;
  } else {
    userAnswer = $("answerText").value.trim();
    if (!userAnswer) {
      alert("Please type your answer.");
      return;
    }
  }

  const result = evaluateAnswer(q, userAnswer, selectedIndex);

  app.answers.push({
    questionId: q.id,
    level: q.level,
    status: result.status,
    score: result.score
  });

  if (result.status === "correct") app.totals.correct += 1;
  else if (result.status === "partial") app.totals.partial += 1;
  else app.totals.incorrect += 1;

  // Best-effort backend call (ignored on failure)
  sendAnswerBackend(q, userAnswer, result).catch(() => {});

  showFeedback(q, result);
}

function evaluateAnswer(question, userAnswer, selectedIndex) {
  if (question.type === "multiple_choice") {
    const isCorrect = selectedIndex === question.correctIndex;
    return {
      isCorrect,
      status: isCorrect ? "correct" : "incorrect",
      score: isCorrect ? 100 : 0,
      feedback: isCorrect
        ? "Great job! That's correct."
        : "That's not quite right.",
      explanation: question.explanation,
      hints: question.hints || []
    };
  }

  // short_text
  const normalized = userAnswer.toLowerCase();
  const keywords = (question.keywords || []).map((k) => k.toLowerCase());
  let matches = 0;
  keywords.forEach((kw) => {
    if (normalized.includes(kw)) matches++;
  });

  let status = "incorrect";
  let score = 0;

  if (matches === 0) {
    status = "incorrect";
    score = 0;
  } else if (matches < Math.max(2, Math.floor(keywords.length / 2))) {
    status = "partial";
    score = 60;
  } else {
    status = "correct";
    score = 100;
  }

  return {
    isCorrect: status === "correct",
    status,
    score,
    feedback:
      status === "correct"
        ? "Nice! You captured the main idea."
        : status === "partial"
        ? "Good start – add a bit more detail next time."
        : "Not quite – read the explanation and try again next time.",
    explanation: question.explanation,
    hints: question.hints || []
  };
}

async function sendAnswerBackend(question, userAnswer, result) {
  try {
    await fetch(
      `http://localhost:8000/answers/${encodeURIComponent(
        app.student.name
      )}/${encodeURIComponent(app.currentTopicKey)}/submit-answer`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question_index: app.currentQuestionIndex,
          user_answer: userAnswer,
          score: result.score,
          status: result.status
        })
      }
    );
  } catch (err) {
    console.warn("Backend answer save failed (ignored):", err.message);
  }
}

// ============================================================================
// FEEDBACK & NEXT QUESTION
// ============================================================================

function showFeedback(question, result) {
  const container = $("feedbackContent");

  const icon =
    result.status === "correct"
      ? "✅"
      : result.status === "partial"
      ? "🟡"
      : "❌";

  const title =
    result.status === "correct"
      ? "Correct"
      : result.status === "partial"
      ? "Almost there"
      : "Incorrect";

  container.innerHTML = `
    <h2>Feedback</h2>
    <h3>${icon} ${title}</h3>
    <p><strong>Score for this question:</strong> ${result.score}%</p>
    <p><strong>Question:</strong> ${escapeHtml(question.question)}</p>
    <p><strong>Explanation:</strong> ${escapeHtml(result.explanation || "")}</p>
    <p><strong>Feedback:</strong> ${escapeHtml(result.feedback || "")}</p>
    ${
      (result.hints || []).length
        ? `<p><strong>Hints:</strong></p>
           <ul>${(result.hints || [])
             .map((h) => `<li>${escapeHtml(h)}</li>`)
             .join("")}</ul>`
        : ""
    }
  `;

  const lesson = app.currentLesson;
  const total = lesson.questions.length;
  const idx = app.currentQuestionIndex;

  const nextBtn = $("nextQuestionBtn");
  if (nextBtn) {
    nextBtn.disabled = false;
    nextBtn.textContent =
      idx < total - 1 ? "Next Question →" : "View Summary →";
  }

  showScreen("feedbackScreen");
}

function handleNextQuestion() {
  const lesson = app.currentLesson;
  if (!lesson) return;

  const total = lesson.questions.length;
  const idx = app.currentQuestionIndex;

  if (idx < total - 1) {
    showQuestion(idx + 1);
  } else {
    showSummary();
  }
}

// ============================================================================
// SUMMARY (with per-level breakdown + navigation)
// ============================================================================

function showSummary() {
  const lesson = app.currentLesson;
  if (!lesson) return;

  const totalQuestions = lesson.questions.length;
  const totalScore =
    app.answers.reduce((sum, a) => sum + a.score, 0) /
    Math.max(totalQuestions, 1);

  // Per-level stats
  const levelStats = {
    1: { count: 0, correct: 0, partial: 0, incorrect: 0 },
    2: { count: 0, correct: 0, partial: 0, incorrect: 0 },
    3: { count: 0, correct: 0, partial: 0, incorrect: 0 }
  };

  app.answers.forEach((a) => {
    const lv = a.level || 1;
    if (!levelStats[lv]) return;
    levelStats[lv].count += 1;
    if (a.status === "correct") levelStats[lv].correct += 1;
    else if (a.status === "partial") levelStats[lv].partial += 1;
    else levelStats[lv].incorrect += 1;
  });

  // Decide recommended next topic (very simple rule for now)
  let recommendedTopicKey = app.currentTopicKey;
  if (
    totalScore >= 85 &&
    app.currentTopicKey === "What is AI?" &&
    LESSONS["Bias & Fairness"]
  ) {
    recommendedTopicKey = "Bias & Fairness";
  }

  const summary = $("summaryContent");

  const levelRows = [1, 2, 3]
    .map((lv) => {
      const s = levelStats[lv];
      if (s.count === 0) return "";
      const acc =
        ((s.correct + 0.5 * s.partial) / Math.max(s.count, 1)) * 100;
      return `
        <tr>
          <td>Level ${lv}</td>
          <td>${s.count}</td>
          <td>${s.correct}</td>
          <td>${s.partial}</td>
          <td>${s.incorrect}</td>
          <td>${acc.toFixed(1)}%</td>
        </tr>
      `;
    })
    .join("");

  summary.innerHTML = `
    <h2>Session Summary – ${escapeHtml(lesson.title)}</h2>
    <p><strong>Student:</strong> ${escapeHtml(app.student.name)}</p>
    <p><strong>Overall Level:</strong> ${escapeHtml(app.student.level)}</p>
    <p><strong>Average Score (this topic):</strong> ${totalScore.toFixed(1)}%</p>
    <p><strong>Total Questions:</strong> ${totalQuestions}</p>
    <p><strong>Correct:</strong> ${app.totals.correct} &nbsp; | &nbsp;
       <strong>Partial:</strong> ${app.totals.partial} &nbsp; | &nbsp;
       <strong>Incorrect:</strong> ${app.totals.incorrect}</p>

    <h3>Progress by Level inside this Topic</h3>
    ${
      levelRows
        ? `
      <div style="overflow-x:auto;">
        <table style="width:100%; border-collapse:collapse; margin-top:0.5rem;">
          <thead>
            <tr>
              <th>Level</th>
              <th>Questions</th>
              <th>Correct</th>
              <th>Partial</th>
              <th>Incorrect</th>
              <th>Approx. Accuracy</th>
            </tr>
          </thead>
          <tbody>
            ${levelRows}
          </tbody>
        </table>
      </div>`
        : "<p>No level data available.</p>"
    }

    <h3 style="margin-top: 1.5rem;">What should I study next?</h3>
    <p>
      ${
        recommendedTopicKey === app.currentTopicKey
          ? "KAITE suggests you spend a bit more time reviewing this topic before moving on."
          : `KAITE suggests you are ready to try <strong>${escapeHtml(
              recommendedTopicKey
            )}</strong> next.`
      }
    </p>

    <div class="button-group" style="margin-top: 1.5rem;">
      <button id="summaryBackToTopicsBtn" class="btn btn--secondary">
        ← Back to Topics
      </button>
      <button id="summaryRepeatTopicBtn" class="btn btn--primary">
        Review this Topic Again
      </button>
      ${
        recommendedTopicKey !== app.currentTopicKey
          ? `<button id="summaryNextTopicBtn" class="btn btn--primary">
               Study Recommended Topic →
             </button>`
          : ""
      }
    </div>
  `;

  // Wire the summary buttons
  const backTopicsBtn = $("summaryBackToTopicsBtn");
  if (backTopicsBtn) {
    backTopicsBtn.onclick = () => showScreen("topicScreen");
  }
  const repeatBtn = $("summaryRepeatTopicBtn");
  if (repeatBtn) {
    repeatBtn.onclick = () => startLesson(app.currentTopicKey);
  }
  const nextTopicBtn = $("summaryNextTopicBtn");
  if (nextTopicBtn) {
    nextTopicBtn.onclick = () => startLesson(recommendedTopicKey);
  }

  // Notify backend about completed session (best effort)
  completeSessionBackend(totalScore).catch(() => {});

  showScreen("summaryScreen");
}

async function completeSessionBackend(totalScore) {
  try {
    await fetch(
      `http://localhost:8000/answers/${encodeURIComponent(
        app.student.name
      )}/${encodeURIComponent(app.currentTopicKey)}/complete-session`,
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ total_score: totalScore })
      }
    );
  } catch (err) {
    console.warn("Backend session complete failed (ignored):", err.message);
  }
}

// ============================================================================
// TEACHER DASHBOARD – STUDENT-CENTRIC VIEW
// ============================================================================

async function handleTeacherLogin() {
  const pwdInput = $("teacherPasswordInput");
  const errorLabel = $("teacherError");
  errorLabel.textContent = "";

  const password = pwdInput.value.trim();
  if (!password) {
    errorLabel.textContent = "Please enter password.";
    return;
  }

  try {
    const res = await fetch(
      `http://localhost:8000/teacher/login?password=${encodeURIComponent(
        password
      )}`,
      { method: "POST" }
    );
    if (!res.ok) throw new Error("Invalid password");

    $("teacherModal").style.display = "none";
    await loadTeacherDashboard();
  } catch (err) {
    errorLabel.textContent =
      "Login failed. Check password or backend status.";
  }
}

async function loadTeacherDashboard() {
  const container = $("teacherContent");
  container.innerHTML = "<p>Loading students…</p>";

  try {
    const res = await fetch("http://localhost:8000/teacher/students");
    const data = await res.json();

    const students = data.students || [];

    if (!students.length) {
      container.innerHTML = `
        <h2>Teacher Dashboard</h2>
        <p>No students found yet.</p>
        <button class="btn btn--secondary" onclick="showScreen('welcomeScreen')">
          ← Back to Home
        </button>
      `;
      showScreen("teacherScreen");
      return;
    }

    container.innerHTML = `
      <h2>Teacher Dashboard</h2>
      <p>Click on a student to view detailed progress.</p>
      <div style="overflow-x:auto; margin-top:1rem;">
        <table style="width:100%; border-collapse:collapse;">
          <thead>
            <tr>
              <th style="text-align:left; padding:0.5rem;">Student</th>
              <th style="text-align:center; padding:0.5rem;">Age</th>
              <th style="text-align:center; padding:0.5rem;">Level</th>
              <th style="text-align:center; padding:0.5rem;">Sessions</th>
              <th style="text-align:center; padding:0.5rem;">Avg Score</th>
              <th style="text-align:center; padding:0.5rem;">Action</th>
            </tr>
          </thead>
          <tbody>
            ${students
              .map(
                (s) => `
              <tr>
                <td style="padding:0.5rem;">${escapeHtml(s.name)}</td>
                <td style="text-align:center; padding:0.5rem;">${s.age ?? "-"}</td>
                <td style="text-align:center; padding:0.5rem;">${escapeHtml(
                  s.level || "-"
                )}</td>
                <td style="text-align:center; padding:0.5rem;">${s.total_sessions}</td>
                <td style="text-align:center; padding:0.5rem;">${(s.average_score || 0).toFixed(
                  1
                )}%</td>
                <td style="text-align:center; padding:0.5rem;">
                  <button 
                    class="btn btn--primary teacher-view-progress" 
                    data-name="${escapeHtml(s.name)}"
                  >
                    View Progress →
                  </button>
                </td>
              </tr>
            `
              )
              .join("")}
          </tbody>
        </table>
      </div>

      <div class="button-group" style="margin-top:1rem;">
        <button class="btn btn--secondary" onclick="showScreen('welcomeScreen')">
          ← Back to Home
        </button>
      </div>
    `;

    // wire per-student buttons
    container
      .querySelectorAll(".teacher-view-progress")
      .forEach((btn) => {
        const name = btn.getAttribute("data-name");
        btn.onclick = () => viewStudentProgress(name);
      });

    showScreen("teacherScreen");
  } catch (err) {
    container.innerHTML = `
      <h2>Teacher Dashboard</h2>
      <p>Could not load teacher data. Is the backend running?</p>
      <button class="btn btn--secondary" onclick="showScreen('welcomeScreen')">
        ← Back to Home
      </button>
    `;
    showScreen("teacherScreen");
  }
}

async function viewStudentProgress(studentName) {
  const container = $("teacherContent");
  container.innerHTML = `<p>Loading progress for ${escapeHtml(studentName)}…</p>`;

  try {
    const [progressRes, recRes] = await Promise.all([
      fetch(
        `http://localhost:8000/teacher/student-progress/${encodeURIComponent(
          studentName
        )}`
      ),
      fetch(
        `http://localhost:8000/teacher/recommendations/${encodeURIComponent(
          studentName
        )}`
      )
    ]);

    const progressData = await progressRes.json();
    let recData = { recommendations: [] };
    try {
      recData = await recRes.json();
    } catch (_) {
      // ignore
    }

    const sessions = progressData.sessions || [];
    const recs = recData.recommendations || [];

    container.innerHTML = `
      <button class="btn btn--secondary" onclick="loadTeacherDashboard()" style="margin-bottom:1rem;">
        ← Back to Student List
      </button>

      <h2>${escapeHtml(progressData.student_name)} (Age ${progressData.age ?? "-"})</h2>
      <p><strong>Level:</strong> ${escapeHtml(progressData.level || "-")}</p>
      <p><strong>Total Sessions:</strong> ${progressData.total_sessions}</p>
      <p><strong>Average Score:</strong> ${progressData.average_score.toFixed(1)}%</p>
      <p><strong>Performance Trend:</strong> ${escapeHtml(progressData.trajectory || "")}</p>

      <h3 style="margin-top:1.5rem;">Recommendations</h3>
      ${
        recs.length
          ? recs
              .map(
                (r) => `
            <div style="padding:0.75rem; margin-bottom:0.5rem; border-left:4px solid #2185d0; background:#f3f6ff;">
              <strong>${escapeHtml(r.type.toUpperCase())}${
                  r.topic ? " – " + escapeHtml(r.topic) : ""
                }</strong>
              <p style="margin:0.25rem 0 0;">${escapeHtml(r.message)}</p>
            </div>
          `
              )
              .join("")
          : "<p>No specific recommendations yet.</p>"
      }

      <h3 style="margin-top:1.5rem;">Session History</h3>
      ${
        sessions.length
          ? `
        <div style="overflow-x:auto;">
          <table style="width:100%; border-collapse:collapse;">
            <thead>
              <tr>
                <th style="padding:0.5rem;">Topic</th>
                <th style="padding:0.5rem; text-align:center;">Score</th>
                <th style="padding:0.5rem; text-align:center;">Grade</th>
                <th style="padding:0.5rem; text-align:center;">Correct</th>
                <th style="padding:0.5rem; text-align:center;">Partial</th>
                <th style="padding:0.5rem; text-align:center;">Incorrect</th>
                <th style="padding:0.5rem; text-align:center;">Date</th>
              </tr>
            </thead>
            <tbody>
              ${sessions
                .map((s) => {
                  const dateStr = s.completed_at
                    ? new Date(s.completed_at).toLocaleDateString()
                    : "";
                  return `
                  <tr>
                    <td style="padding:0.5rem;">${escapeHtml(s.topic)}</td>
                    <td style="padding:0.5rem; text-align:center;">${s.score.toFixed(1)}%</td>
                    <td style="padding:0.5rem; text-align:center;">${escapeHtml(s.grade)}</td>
                    <td style="padding:0.5rem; text-align:center;">${s.correct_count}</td>
                    <td style="padding:0.5rem; text-align:center;">${s.partial_count}</td>
                    <td style="padding:0.5rem; text-align:center;">${s.incorrect_count}</td>
                    <td style="padding:0.5rem; text-align:center;">${dateStr}</td>
                  </tr>
                `;
                })
                .join("")}
            </tbody>
          </table>
        </div>
      `
          : "<p>No sessions recorded yet for this student.</p>"
      }
    `;

    showScreen("teacherScreen");
  } catch (err) {
    container.innerHTML = `
      <p>Could not load student progress. Please try again.</p>
      <button class="btn btn--secondary" onclick="loadTeacherDashboard()">
        ← Back to Student List
      </button>
    `;
    showScreen("teacherScreen");
  }
}

// ============================================================================
// UTILS
// ============================================================================

function escapeHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}