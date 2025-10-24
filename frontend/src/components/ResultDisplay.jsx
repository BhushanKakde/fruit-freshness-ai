import React from "react";

function ResultDisplay({ result }) {
  if (!result) return null;

  return (
    <div className="bg-white shadow-lg rounded-2xl p-6 mt-6 w-full max-w-md mx-auto text-center">
      <h2 className="text-xl font-bold text-gray-800 mb-2">Prediction Result</h2>
      <p className="text-lg">
        🥭 Fruit Type: <strong>{result.fruit_type}</strong>
      </p>
      <p className="text-lg">
        🍏 Freshness: <strong>{result.freshness}</strong>
      </p>
    </div>
  );
}

export default ResultDisplay;
