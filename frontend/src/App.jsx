import { useState } from "react";

function App() {

  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");

  const uploadInvoice = async () => {

    if (!file) {
      alert("Please select a file");
      return;
    }

    const formData = new FormData();
    formData.append("invoice", file);

    const response = await fetch("http://127.0.0.1:5000/upload", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    setResult(JSON.stringify(data, null, 2));
  };

  return (
    <div style={{ padding: "30px" }}>

      <h1>AI Invoice Processing</h1>

      <input
        type="file"
        accept=".pdf,.jpg,.jpeg,.png"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br /><br />

      <button onClick={uploadInvoice}>
        Upload Invoice
      </button>

      <pre>{result}</pre>

    </div>
  );
}

export default App;