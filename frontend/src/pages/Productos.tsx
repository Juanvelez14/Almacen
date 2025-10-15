import { useEffect, useState } from "react";
import { api } from "../api";

interface Producto {
  id: number;
  nombre: string;
  precio: number;
  stock: number;
}

export default function Productos() {
  const [productos, setProductos] = useState<Producto[]>([]);

  useEffect(() => {
    api<Producto[]>("/productos").then(setProductos).catch(console.error);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>🧸 Lista de Productos</h1>
      <table border={1} cellPadding={8} style={{ marginTop: 10 }}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Precio</th>
            <th>Stock</th>
          </tr>
        </thead>
        <tbody>
          {productos.map((p) => (
            <tr key={p.id}>
              <td>{p.id}</td>
              <td>{p.nombre}</td>
              <td>${p.precio.toLocaleString()}</td>
              <td>{p.stock}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
