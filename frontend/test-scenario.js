// frontend/test-scenario.js
// AUTO-RUN TEST SCENARIOS - SIMPLIFIED & WORKING

(function() {
  console.log("✅ test-scenario.js loaded");

  // Open modal
  window.openTestModal = function() {
    console.log("openTestModal called");
    const modal = document.getElementById("testModal");
    if (modal) {
      modal.style.display = "flex";
      console.log("✅ Modal displayed");
    }
  };

  // Close modal
  window.closeTestModal = function() {
    console.log("closeTestModal called");
    const modal = document.getElementById("testModal");
    if (modal) {
      modal.style.display = "none";
    }
  };

  // START TEST SCENARIO - THE MAIN FUNCTION
  window.startTestScenario = function(performanceLevel) {
    console.log("🚀 startTestScenario called with level:", performanceLevel);
    
    // Step 1: Close modal
    closeTestModal();
    
    // Step 2: Set test mode
    window.isTestMode = true;
    window.currentTestMode = performanceLevel;
    console.log("✅ Test mode enabled, level:", performanceLevel);
    
    // Step 3: Set student name
    if (performanceLevel === "excellent") {
      window.testStudentName = "Alex (Test Mode)";
    } else if (performanceLevel === "average") {
      window.testStudentName = "Brian (Test Mode)";
    } else {
      window.testStudentName = "Todd (Test Mode)";
    }
    console.log("✅ Test student name set:", window.testStudentName);
    
    // Step 4: Pre-generate answers
    if (window.pregenerateTestAnswers) {
      window.pregenerateTestAnswers(performanceLevel);
      console.log("✅ Answers pre-generated for level:", performanceLevel);
    } else {
      console.error("❌ pregenerateTestAnswers not found");
    }
    
    // Step 5: Update app state
    if (window.app) {
      window.app.student.name = window.testStudentName;
      console.log("✅ App student updated");
    }
    
    // Step 6: Start the lesson
    if (window.startLesson) {
      console.log("Starting lesson: What is AI?");
      window.startLesson("What is AI?");
      console.log("✅ Lesson started");
    } else {
      console.error("❌ startLesson not found");
      return;
    }
    
    // Step 7: Auto-start questions after 1 second
    setTimeout(function() {
      console.log("Auto-starting questions...");
      const btn = document.getElementById("startQuestionsBtn");
      if (btn) {
        btn.click();
        console.log("✅ Questions auto-started");
      } else {
        console.error("❌ startQuestionsBtn not found");
      }
    }, 1000);
  };

  // Back to home
  window.backToHome = function() {
    console.log("backToHome called");
    window.isTestMode = false;
    window.currentTestMode = null;
    if (window.showScreen) {
      window.showScreen("welcomeScreen");
      console.log("✅ Returned to welcome screen");
    }
  };

  console.log("✅ All test functions exposed to window");
})();