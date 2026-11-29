import { useState } from "react";

function App() {
  // Estados del formulario (Contrato con el Backend)
  const [salarioBase, setSalarioBase] = useState("");
  const [fechaInicio, setFechaInicio] = useState("2026-10-01");
  const [fechaFin, setFechaFin] = useState("2026-10-15");
  const [horaInicio, setHoraInicio] = useState("06:00");
  const [horaSalida, setHoraSalida] = useState("15:00");
  const [diasDescanso, setDiasDescanso] = useState("");
  const [diasAusencia, setDiasAusencia] = useState("");

  // Nuevo estado para almacenar la respuesta del backend y pintarla en pantalla
  const [resultadoNomina, setResultadoNomina] = useState(null);

  const handleCalcular = async () => {
    // Limpiamos el resultado anterior mientras se procesa el nuevo cálculo
    setResultadoNomina(null);

    const formatoDiasDescanso = diasDescanso
      ? diasDescanso.split(",").map((d) => d.trim()).filter(Boolean)
      : [];

    const formatoDiasAusencia = diasAusencia
      ? diasAusencia.split(",").map((d) => d.trim()).filter(Boolean)
      : [];

    const datosNomina = {
      salario_base: Number(salarioBase),
      fecha_inicio: fechaInicio,
      fecha_fin: fechaFin,
      hora_inicio: horaInicio,
      hora_salida: horaSalida,
      dias_descanso: formatoDiasDescanso,
      dias_ausencia: formatoDiasAusencia
    };

    try {
      const respuesta = await fetch("http://127.0.0.1:8000/calcular-nomina", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(datosNomina)
      });
      
      if (!respuesta.ok) {
        throw new Error("El servidor de FastAPI reporto un error con el procesamiento de datos");
      }

      const resultado = await respuesta.json();

      console.log("Respuesta exitosa de FastAPI:", resultado);
      
      // Guardamos el objeto de Python en el estado de React para renderizarlo
      setResultadoNomina(resultado);

    } catch (error) {
      console.error("Error de conexion", error);
      alert("No se pudo conectar con el backend. Revisar el servidor");
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "sans-serif", maxWidth: "700px", margin: "0 auto" }}>
      <h1>Calculadora de Nomina para BPO</h1>
      <p>Interfaz conectada al motor de leyes laborales en FastAPI.</p>

      {/* Contenedor del Formulario */}
      <div style={{ backgroundColor: "#fdfdfd", padding: "20px", borderRadius: "8px", border: "1px solid #e0e0e0" }}>
        
        {/* Campo 1: Salario Base */}
        <div style={{ marginTop: "15px" }}>
          <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>
            Salario Base Mensual:
          </label>
          <input
            type="number"
            value={salarioBase}
            onChange={(e) => setSalarioBase(e.target.value)}
            placeholder="Ej: 1300000"
            style={{ padding: "8px", fontSize: "16px", width: "100%" }}
          />
        </div>

        {/* Campo 2 y 3: Fechas de Inicio y Fin */}
        <div style={{ display: "flex", gap: "20px", marginTop: "15px" }}>
          <div style={{ flex: 1 }}>
            <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>Fecha Inicio:</label>
            <input
              type="date"
              value={fechaInicio}
              onChange={(e) => setFechaInicio(e.target.value)}
              style={{ padding: "8px", fontSize: "16px", width: "100%" }}
            />
          </div>
          <div style={{ flex: 1 }}>
            <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>Fecha Fin:</label>
            <input
              type="date"
              value={fechaFin}
              onChange={(e) => setFechaFin(e.target.value)}
              style={{ padding: "8px", fontSize: "16px", width: "100%" }}
            />
          </div>
        </div>

        {/* Campo 4 y 5: Horarios de Turno */}
        <div style={{ display: "flex", gap: "20px", marginTop: "15px" }}>
          <div style={{ flex: 1 }}>
            <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>Hora Inicio Turno:</label>
            <input
              type="time"
              value={horaInicio}
              onChange={(e) => setHoraInicio(e.target.value)}
              style={{ padding: "8px", fontSize: "16px", width: "100%" }}
            />
          </div>
          <div style={{ flex: 1 }}>
            <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>Hora Salida Turno:</label>
            <input
              type="time"
              value={horaSalida}
              onChange={(e) => setHoraSalida(e.target.value)}
              style={{ padding: "8px", fontSize: "16px", width: "100%" }}
            />
          </div>
        </div>

        {/* Campo 6: Días de Descanso */}
        <div style={{ marginTop: "15px" }}>
          <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>
            Días de Descanso (separados por comas):
          </label>
          <input
            type="text"
            value={diasDescanso}
            onChange={(e) => setDiasDescanso(e.target.value)}
            placeholder="Ej: 2026-10-05, 2026-10-12"
            style={{ padding: "8px", fontSize: "16px", width: "100%" }}
          />
        </div>

        {/* Campo 7: Días de Ausencia */}
        <div style={{ marginTop: "15px" }}>
          <label style={{ display: "block", marginBottom: "8px", fontWeight: "bold" }}>
            Días de Ausencia (separados por comas):
          </label>
          <input
            type="text"
            value={diasAusencia}
            onChange={(e) => setDiasAusencia(e.target.value)}
            placeholder="Ej: 2026-10-08"
            style={{ padding: "8px", fontSize: "16px", width: "100%" }}
          />
        </div>

        {/* Boton de calculo */}
        <div style={{ marginTop: "25px" }}>
          <button
            onClick={handleCalcular}
            style={{
              backgroundColor: "#007BFF",
              color: "white",
              padding: "12px 24px",
              fontSize: "16px",
              border: "none",
              borderRadius: "6px",
              cursor: "pointer",
              width: "100%",
              fontWeight: "bold"
            }}
          >
            Calcular Nomina con FastAPI
          </button>
        </div>

      </div> {/* <-- Aquí cerramos correctamente el contenedor del formulario */}

      {/* RENDERIZADO CONDICIONAL: Se adapta dinámicamente a lo que devuelva Python */}
      {resultadoNomina && (
        <div style={{ marginTop: "30px", padding: "25px", backgroundColor: "#e9f7ef", borderRadius: "8px", border: "1px solid #a3e4d7" }}>
          <h2 style={{ color: "#117a65", marginTop: "0" }}>✨ Resultado del Cálculo de Nómina</h2>
          
          {/* Caso 1: Si no hubo ausencias (Devengado Final) */}
          {resultadoNomina["devengado final"] !== undefined && (
            <div style={{ fontSize: "18px", marginBottom: "10px" }}>
              <strong>Devengado Final:</strong> <span style={{ color: "#27ae60", fontWeight: "bold" }}>${resultadoNomina["devengado final"]}</span>
            </div>
          )}

          {/* Caso 2: Si hubo ausencias (Muestra Justificado e Injustificado) */}
          {resultadoNomina["devengado justificado"] !== undefined && (
            <>
              <div style={{ fontSize: "18px", marginBottom: "10px" }}>
                <strong>Devengado Justificado:</strong> <span style={{ color: "#2980b9", fontWeight: "bold" }}>${resultadoNomina["devengado justificado"]}</span>
              </div>
              <div style={{ fontSize: "18px", marginBottom: "10px" }}>
                <strong>Devengado Injustificado:</strong> <span style={{ color: "#c0392b", fontWeight: "bold" }}>${resultadoNomina["devengado injustificado"]}</span>
              </div>
            </>
          )}

          <p style={{ fontSize: "14px", color: "#555", margin: "15px 0 0 0" }}>
            * Cálculo procesado exitosamente por el motor de Python basándose en el Código Sustantivo del Trabajo.
          </p>
        </div>
      )}

    </div>
  );
}

export default App;