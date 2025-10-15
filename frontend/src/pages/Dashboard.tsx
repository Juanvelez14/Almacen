import { useState } from "react";
import Productos from "./Productos"; // más adelante haremos esta página
import "./Dashboard.css";
import Ventas from "./Ventas";


function Dashboard({ user }: { user: any }) {
  const [activeTab, setActiveTab] = useState("inicio");

  return (
    <div className="dashboard">
      <aside className="sidebar">
        <h3>🛍️ Almacén</h3>
        <ul>
          {user.rol === "administrador" && (
            <li onClick={() => setActiveTab("productos")}>📦 Productos</li>
          )}
          <li onClick={() => setActiveTab("ventas")}>💰 Ventas</li>
          <li onClick={() => setActiveTab("reportes")}>📊 Reportes</li>
          <li onClick={() => setActiveTab("inicio")}>🏠 Inicio</li>
        </ul>
      </aside>

      <main className="main-content">
        {activeTab === "inicio" && <h2>Bienvenido, {user.nombre} 💖</h2>}
        {activeTab === "productos" && <Productos />}
        {activeTab === "ventas" && <p>Sección de Ventas en desarrollo</p>}
        {activeTab === "reportes" && <p>Sección de Reportes en desarrollo</p>}
        {activeTab === "ventas" && <Ventas user={user} />}

      </main>
    </div>
  );
}

export default Dashboard;
