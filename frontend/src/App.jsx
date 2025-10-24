import React, { useState } from "react";
import UploadImage from "./components/UploadImage";
import WebcamCapture from "./components/WebcamCapture";
import ResultDisplay from "./components/ResultDisplay";

function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-100 via-blue-50 to-yellow-100 flex flex-col items-center py-10">
      <h1 className="text-4xl font-bold text-gray-800 mb-8">
        🍎 Fruit Freshness Detector
      </h1>

      <div className="flex flex-col md:flex-row gap-6">
        <UploadImage setResult={setResult} />
        <WebcamCapture setResult={setResult} />
      </div>

      <ResultDisplay result={result} />
    </div>
  );
}

export default App;
