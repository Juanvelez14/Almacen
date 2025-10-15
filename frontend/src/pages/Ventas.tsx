import { useEffect, useState } from "react";
import api from "../api/axiosConfig";
import "./Ventas.css";

interface Producto {
  id: number;
  nombre: string;
  precio: number;
  stock: number;
}

interface ItemVenta {
  producto_id: number;
  nombre: string;
  cantidad: number;
  precio_unitario: number;
}

function Ventas({ user }: { user: any }) {
  const [productos, setProductos] = useState<Producto[]>([]);
  const [items, setItems] = useState<ItemVenta[]>([]);
  const [formaPago, setFormaPago] = useState("Efectivo");
  const [mensaje, setMensaje] = useState("");

  // 🔹 Cargar productos disponibles
  useEffect(() => {
    api.get("/productos").then((res) => setProductos(res.data));
  }, []);

  // 🔹 Agregar un producto al carrito
  const agregarItem = (p: Producto) => {
    if (p.stock <= 0) return alert("⚠️ Sin stock disponible.");
    const cantidad = parseInt(prompt(`¿Cuántas unidades de ${p.nombre}?`) || "1");
    if (!cantidad || cantidad <= 0) return;

    const existente = items.find((i) => i.producto_id === p.id);
    if (existente) {
      existente.cantidad += cantidad;
      setItems([...items]);
    } else {
      setItems([
        ...items,
        {
          producto_id: p.id,
          nombre: p.nombre,
          cantidad,
          precio_unitario: p.precio,
        },
      ]);
    }
  };

  // 🔹 Eliminar item del carrito
  const eliminarItem = (id: number) => {
    setItems(items.filter((i) => i.producto_id !== id));
  };

  // 🔹 Calcular total
  const total = items.reduce(
    (acc, it) => acc + it.cantidad * it.precio_unitario,
    0
  );

  // 🔹 Confirmar venta
  const confirmarVenta = async () => {
    if (items.length === 0) return alert("Agrega al menos un producto.");

    try {
      const payload = {
        usuario_id: user.id,
        forma_pago: formaPago,
        items: items.map((i) => ({
          producto_id: i.producto_id,
          cantidad: i.cantidad,
          precio_unitario: i.precio_unitario,
        })),
      };

      const res = await api.post("/ventas", payload);
      setMensaje(`✅ Venta registrada con total de $${res.data.total}`);
      setItems([]);
    } catch (error) {
      setMensaje("❌ Error al registrar la venta.");
    }
  };

  return (
    <div className="ventas-container">
      <h2>💰 Registro de Ventas</h2>

      <div className="productos-lista">
        {productos.map((p) => (
          <div key={p.id} className="producto-card">
            <h4>{p.nombre}</h4>
            <p>Precio: ${p.precio.toFixed(2)}</p>
            <p>Stock: {p.stock}</p>
            <button onClick={() => agregarItem(p)}>Agregar</button>
          </div>
        ))}
      </div>

      <h3>🧾 Carrito</h3>
      <table className="carrito-tabla">
        <thead>
          <tr>
            <th>Producto</th>
            <th>Cantidad</th>
            <th>Precio</th>
            <th>Subtotal</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {items.map((it) => (
            <tr key={it.producto_id}>
              <td>{it.nombre}</td>
              <td>{it.cantidad}</td>
              <td>${it.precio_unitario.toFixed(2)}</td>
              <td>${(it.cantidad * it.precio_unitario).toFixed(2)}</td>
              <td>
                <button onClick={() => eliminarItem(it.producto_id)}>🗑️</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <div className="acciones">
        <select value={formaPago} onChange={(e) => setFormaPago(e.target.value)}>
          <option>Efectivo</option>
          <option>Tarjeta</option>
          <option>Transferencia</option>
        </select>

        <h3>Total: ${total.toFixed(2)}</h3>
        <button onClick={confirmarVenta}>Confirmar Venta</button>
      </div>

      {mensaje && <p className="mensaje">{mensaje}</p>}
    </div>
  );
}

export default Ventas;
