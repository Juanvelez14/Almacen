import { useState } from "react";
import api from "../api/axiosConfig";
import "./Login.css";

interface LoginProps {
  onLogin: (user: any) => void;
}

function Login({ onLogin }: LoginProps) {
  const [usuario, setUsuario] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");

    try {
      const response = await api.post("/usuarios/login", {
        usuario,
        password,
      });
      onLogin(response.data); // enviamos el usuario al componente principal
    } catch {
      setError("❌ Usuario o contraseña incorrectos");
    }
  };

  return (
    <div className="login-container">
      <form className="login-form" onSubmit={handleSubmit}>
        <h2>💖 Bienvenido al Almacén Familiar</h2>
        <p>Inicia sesión para continuar</p>

        <input
          type="text"
          placeholder="Usuario"
          value={usuario}
          onChange={(e) => setUsuario(e.target.value)}
          required
        />

        <input
          type="password"
          placeholder="Contraseña"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />

        {error && <p className="error">{error}</p>}

        <button type="submit">Ingresar</button>
      </form>
    </div>
  );
}

export default Login;
