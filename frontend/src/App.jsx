import { useState } from "react";

function App() {
  const [userResponse, setUserResponse] = useState("");
  const [productResponse, setProductResponse] = useState("");

  const getUsers = async () => {
    const response = await fetch("/api/users");
    const data = await response.json();

    setUserResponse(JSON.stringify(data, null, 2));
  };

  const getProducts = async () => {
    const response = await fetch("/api/products");
    const data = await response.json();

    setProductResponse(JSON.stringify(data, null, 2));
  };

  return (
    <div style={{ padding: 40, fontFamily: "Arial" }}>
      <h1>Prototype Deployment</h1>

      <p>React is running successfully 🚀</p>

      <button onClick={getUsers}>Call User Service</button>

      <button onClick={getProducts} style={{ marginLeft: 20 }}>
        Call Product Service
      </button>

      <h2>User Service Response</h2>

      <pre>{userResponse}</pre>

      <h2>Product Service Response</h2>

      <pre>{productResponse}</pre>
    </div>
  );
}

export default App;
