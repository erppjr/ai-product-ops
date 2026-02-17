# Entregable: AI Product Ops - A1

**Estudiante:** [Jose cuenca del castillo]
**Repositorio:** https://github.com/erppjr/ai-product-ops

---

## Brief 1: Contact Center L1 ("Ahorro TI que destruye SI")

### 1. Simulación (Costes)
**Escenario A: Nano (Modelo Barato)**
*   Precio: 0.20 €/1k tokens
*   FCR: 55%
*   Coste TI: ~1,800 €
*   Coste Operativo (Humano): ~21,600 €
*   **Coste Total: ~23,400 €**

**Escenario B: Pro (Modelo Equilibrado)**
*   Precio: 0.80 €/1k tokens
*   FCR: 72%
*   Coste TI: ~7,200 €
*   Coste Operativo (Humano): ~13,440 €
*   **Coste Total: ~20,640 €**

### 2. Decisión Final
Se selecciona el modelo **Pro**. Aunque el coste de API es 4 veces mayor, el ahorro en horas de agente (al reducir el rebote del 45% al 28%) compensa sobradamente la inversión. El ahorro neto mensual es de **2,760 €** respecto al modelo barato. "Lo barato sale caro" cuando se ignora el coste del retrabajo humano.

### 3. Diseño del Sistema (Pipeline)
*   **Pipeline**: Auth -> RAG -> Inferencia -> Auditoría -> Validación Humana (Score < 60%).
*   **Roles**: Service Owner (Presupuesto), SRE (Kill Switch), DPO (Datos).
*   **Métricas**: FCR (>70%), Coste Total (<21k€), Latencia p95 (<3s).

---

## Brief 2: HR / PeopleOps ("PII Primero")

### 1. Simulación (Costes)
**Escenario A: Pro (Equilibrado)**
*   Precio: 0.80 €/1k tokens
*   FCR: 72%
*   Coste TI: ~2,640 €
*   Coste Operativo: ~7,560 €
*   **Coste Total: ~10,200 €**

**Escenario B: Ultra (Alta Calidad)**
*   Precio: 2.50 €/1k tokens
*   FCR: 85%
*   Coste TI: ~8,250 €
*   Coste Operativo: ~4,050 €
*   **Coste Total: ~12,300 €**

### 2. Decisión Final
Se selecciona el modelo **Pro**, pero con una condición estricta: **"Safety First"**.
Aunque el modelo Ultra reduce el rebote, el riesgo principal es la fuga de información (PII). El ahorro de 2,100 € del modelo Pro se invierte en capas de seguridad (Filtro PII obligatorio) y revisión humana. No obstante, si el presupuesto lo permite, Ultra sería preferible por su menor tasa de alucinación. **Decisión equilibrada: Pro + Filtros Robustos.**

### 3. Diseño del Sistema (Pipeline)
*   **Orden Crítico**: Auth -> **Filtro PII** -> RAG -> Inferencia -> Auditoría -> Validación Humana.
    *   *Nota*: El Filtro PII debe ir **antes** que el RAG o la Inferencia para evitar enviar datos sensibles a la LLM.
*   **Roles**: Data Policy Owner (Legal/HR) es el rol más importante. Kill Switch en manos de SRE.
*   **Métricas**: Tasa de Fuga PII (debe ser 0), Tasa de Alucinación (<0.01).
*   **Política de Datos**: "Nadie accede a los logs en crudo sin anonimización".

---

## Brief 3: ITSM ("Triage y Enrutado")

### 1. Simulación (Costes)
**Escenario A: Nano (Súper Rápido)**
*   Precio: 0.20 €/1k tokens
*   FCR: 55%
*   Coste TI: ~840 €
*   Coste Operativo: ~9,900 €
*   **Coste Total: ~10,740 €**

**Escenario B: Pro (Equilibrado)**
*   Precio: 0.80 €/1k tokens
*   FCR: 72%
*   Coste TI: ~3,360 €
*   Coste Operativo: ~6,160 €
*   **Coste Total: ~9,520 €**

### 2. Decisión Final
Se selecciona el modelo **Pro**.
Contraintuitivamente, el modelo "barato" (Nano) sale **más caro** (+1,200 €/mes) debido al alto volumen de tickets mal clasificados que requieren intervención humana. Además, en ITSM, clasificar mal un ticket crítico (Safety) tiene un riesgo operativo inaceptable. El modelo Pro ofrece el mejor balance entre latencia, coste y precisión.

### 3. Diseño del Sistema (Pipeline)
*   **Pipeline**: Auth -> Inferencia (Clasificación) -> Auditoría -> Validación Humana (Muestreo + Severidad Alta).
    *   *Nota*: No es necesario RAG si el modelo ya conoce las categorías, salvo que la taxonomía sea muy compleja.
*   **Roles**: Service Owner ITSM.
*   **Métricas**: % Triage Correcto (Outcome), % Error Crítico (Safety).
*   **SLO**: Latencia p95 < 1.5s (para no ralentizar la creación del ticket).

---
## Conclusión Global del Ejercicio

En los tres escenarios, la optimización puramente técnica (precio del token) resultó ser una **trampa ("La trampa de la optimización")**. El enfoque de **AI Product Ops** demuestra que el Coste Total (TI + Operativo) y los Riesgos (Safety/PII) son los verdaderos drivers de decisión.

