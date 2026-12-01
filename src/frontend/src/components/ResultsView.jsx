import React from 'react';

const ResultsView = ({ session, questions }) => {
  if (!session) return <div>No session data</div>;

  const correctAnswers = session.answers.filter(a => {
    const question = questions.find(q => q.id === a.questionId);
    return question && question.answer === a.answer;
  }).length;

  const incorrectAnswers = session.answers.length - correctAnswers;
  
  return (
    <div className="results-view">
      <div className="results-header">
        <h2>Test Results</h2>
        <p>Score: {session.score} / {session.questions.length}</p>
        <p className={`result-status ${session.passed ? 'pass' : 'fail'}`}>
          {session.passed ? 'Pass' : 'Fail'}
        </p>
      </div>
      
      <div className="results-summary">
        <div className="summary-item">
          <span>Correct Answers</span>
          <span>{correctAnswers}</span>
        </div>
        <div className="summary-item">
          <span>Incorrect Answers</span>
          <span>{incorrectAnswers}</span>
        </div>
        <div className="summary-item">
          <span>Percentage</span>
          <span>{Math.round((correctAnswers / session.questions.length) * 100)}%</span>
        </div>
      </div>
      
      <div className="results-actions">
        <button className="action-button">Review Answers</button>
        <button className="action-button">Retry Test</button>
        <button className="action-button">Back to Menu</button>
      </div>
    </div>
  );
};

export default ResultsView;