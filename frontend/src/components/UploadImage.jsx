import React, { useState } from "react";
import axios from "axios";

function UploadImage() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    if (!file) return alert("Please select an image first!");
    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/predict/upload", // updated endpoint
        formData,
        { headers: { "Content-Type": "multipart/form-data" } }
      );
      setResult(res.data); // { fruit: "tomato", confidence: 0.92 }
    } catch (error) {
      alert("Error while predicting. Check backend!");
      setResult(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white shadow-lg rounded-2xl p-6 w-full max-w-md mx-auto text-center">
      <h2 className="text-xl font-semibold mb-4">Upload Fruit Image</h2>
      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
        className="mb-3"
      />
      <button
        onClick={handleUpload}
        className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 mb-4"
      >
        {loading ? "Predicting..." : "Upload & Predict"}
      </button>

      {/* Show result */}
      {result && (
        <div className="mt-4 text-left bg-gray-100 p-4 rounded-lg">
          <p>
            <strong>Fruit:</strong> {result.fruit}
          </p>
          <p>
            <strong>Freshness:</strong> {Math.round(result.confidence * 100)}%
          </p>
        </div>
      )}
    </div>
  );
}

export default UploadImage;
