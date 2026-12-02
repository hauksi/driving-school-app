import React from 'react';

const ResultsView = ({ session, questions }) => {
  if (!session) return <div>Engin gögn um prófið</div>;

  const correctAnswers = session.answers.filter(a => {
    const question = questions.find(q => q.id === a.questionId);
    return question && question.answer === a.answer;
  }).length;

  const incorrectAnswers = session.answers.length - correctAnswers;
  
  return (
    <div className="results-view">
      <div className="results-header">
        <h2>Niðurstöður</h2>
        <p>Score: {session.score} / {session.questions.length}</p>
        <p className={`result-status ${session.passed ? 'pass' : 'fail'}`}>
          {session.passed ? 'Staðið' : 'Fallið'}
        </p>
      </div>
      
      <div className="results-summary">
        <div className="summary-item">
          <span>Rétt svör</span>
          <span>{correctAnswers}</span>
        </div>
        <div className="summary-item">
          <span>Röng svör</span>
          <span>{incorrectAnswers}</span>
        </div>
        <div className="summary-item">
          <span>Hlutfall</span>
          <span>{Math.round((correctAnswers / session.questions.length) * 100)}%</span>
        </div>
      </div>
      
      <div className="results-actions">
        <button className="action-button">Fara yfir svör</button>
        <button className="action-button">Reyna aftur</button>
        <button className="action-button">Til baka</button>
      </div>
    </div>
  );
};

export default ResultsView;