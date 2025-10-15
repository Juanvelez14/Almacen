import { useState } from "react";
import { api } from "../api";

export default function NuevaVenta() {
  const [usuario_id] = useState(1);
  const [forma_pago, setFormaPago] = useState("EFECTIVO");
  const [producto_id, setProductoId] = useState<number>(1);
  const [cantidad, setCantidad] = useState<number>(1);
  const [precio, setPrecio] = useState<number>(0);

  async function crearVenta() {
    const venta = {
      usuario_id,
      forma_pago,
      items: [
        { producto_id, cantidad, precio_unitario: precio }
      ],
    };

    const res = await api<{ venta_id: number; total: number }>("/ventas", {
      method: "POST",
      body: JSON.stringify(venta),
    });

    alert(`Venta creada #${res.venta_id} - Total $${res.total.toLocaleString()}`);
  }

  return (
    <div className="container">
      <h1>Registrar Venta</h1>
      <label>
        ID Producto:
        <input type="number" value={producto_id} onChange={e => setProductoId(Number(e.target.value))} />
      </label>
      <label>
        Cantidad:
        <input type="number" value={cantidad} onChange={e => setCantidad(Number(e.target.value))} />
      </label>
      <label>
        Precio:
        <input type="number" value={precio} onChange={e => setPrecio(Number(e.target.value))} />
      </label>
      <label>
        Forma de pago:
        <select value={forma_pago} onChange={e => setFormaPago(e.target.value)}>
          <option value="EFECTIVO">Efectivo</option>
          <option value="TARJETA">Tarjeta</option>
          <option value="MIXTO">Mixto</option>
        </select>
      </label>
      <br />
      <button onClick={crearVenta}>Guardar venta</button>
    </div>
  );
}
