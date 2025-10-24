import React, { useRef, useState } from "react";
import Webcam from "react-webcam";
import axios from "axios";

function WebcamCapture() {
  const webcamRef = useRef(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const captureAndSend = async () => {
    if (!webcamRef.current) return;
    setLoading(true);

    // Capture image from webcam
    const imageSrc = webcamRef.current.getScreenshot();
    // Convert base64 to blob
    const blob = await (await fetch(imageSrc)).blob();

    const formData = new FormData();
    formData.append("file", blob, "capture.jpg");

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/predict/upload",
        formData,
        { headers: { "Content-Type": "multipart/form-data" } }
      );
      setResult(res.data);
    } catch (err) {
      console.error(err);
      alert("Backend error! Make sure your server is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="text-center">
      <Webcam
        audio={false}
        ref={webcamRef}
        screenshotFormat="image/jpeg"
        width={320}
        height={240}
        className="mx-auto rounded-lg"
      />
      <div className="mt-4">
        <button
          onClick={captureAndSend}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
        >
          {loading ? "Detecting..." : "Detect Fruit"}
        </button>
      </div>

      {result && (
        <div className="mt-4 bg-white p-4 rounded-lg shadow-md">
          {result.error ? (
            <p className="text-red-600">{result.error}</p>
          ) : (
            <>
              <h3 className="text-lg font-semibold">
                Fruit: {result.fruit}
              </h3>
              <p>Freshness: {result.confidence * 100}%</p>
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default WebcamCapture;
