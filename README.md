# AI Product Ops: De Modelo a Sistema (Streamlit)

App didáctica para obligar decisiones de diseño (trade-offs) en sistemas IA:
- Framework (People/Process/Data/Tech/Policy)
- Simulador TI vs SI (coste API vs retrabajo humano)
- Wizard de diseño (pipeline, roles, métricas, guardrails)
- Auditoría y reporte (SDD en Markdown/PDF)

## Ejecutar (local)
```bash
pip install -r requirements.txt
streamlit run app.py
Desplegar (Streamlit Community Cloud)
En tu workspace, pulsa Create app, elige repo/branch y el entrypoint app.py.
En Advanced settings, selecciona versión de Python y pega secretos si los hubiera.
(Ver documentación oficial de Deploy + Python version + Secrets.)

---

## 4) Desplegar en Streamlit Community Cloud (web)
Pasos (según la guía oficial):

1. Ve a tu workspace en `share.streamlit.io` y pulsa **Create app**. :contentReference[oaicite:1]{index=1}  
2. Selecciona **repo**, **branch** y **file path** (entrypoint): `app.py`. :contentReference[oaicite:2]{index=2}  
3. (Opcional) **Advanced settings**:
   - Elige versión de Python desde el desplegable (por defecto Community Cloud usa 3.12). :contentReference[oaicite:3]{index=3}  
   - Si hay secretos, pégalos en el campo **Secrets** (NO se commitea `secrets.toml`). :contentReference[oaicite:4]{index=4}  
4. Deploy.

Notas de dependencias:
- Pon `requirements.txt` en la raíz o junto al entrypoint. :contentReference[oaicite:5]{index=5}  
- Community Cloud instala dependencias a partir de ese archivo. :contentReference[oaicite:6]{index=6}  

---



## Soluciones

Puedes encontrar las respuestas detalladas a los 3 briefs en el archivo:
[SOLUCIONES_AI_PRODUCT_OPS.md](SOLUCIONES_AI_PRODUCT_OPS.md)

---

Casos de uso para AI Product Ops: De Modelo a Sistema (Streamlit)
A continuación tienes 3 briefs A1 (individuales) listos para usar con la app “AI Product Ops: De Modelo a Sistema”. Cada brief incluye: plantilla estudiante, guía docente, rúbrica 100 puntos, checklist, cronograma y riesgos.
A1-B01 — Contact Center: “Ahorro TI que destruye SI”
1) Enunciado (para estudiantes)
Supuesto/escenario: Eres Product Ops de un contact center L1 (soporte general). El CFO pide “modelo barato” para reducir factura API. El Service Owner sospecha que el retrabajo humano puede disparar el coste real.
Tu tarea es diseñar el sistema (no solo el modelo) y justificar trade-offs TI vs SI.
2) Datos de entrada (para el simulador)
Parámetro
Valor
Tickets/mes
10.000
Tokens por ticket (estimado)
900
Coste hora agente
24 €
AHT por ticket que rebota
12 min
Presets a comparar
Nano vs Pro vs Ultra
Instrucción: Ejecuta al menos 2 escenarios (p.ej., Nano vs Pro) y analiza coste TI, coste operativo y coste total.
3) Tareas en la app (paso a paso)
Simulador TI vs SI: corre escenarios y registra métricas (coste TI / operativo / total).
Diseñador (Wizard):
Pipeline mínimo recomendado: Auth + RAG + Inferencia + Auditoría.
Decide si incluyes Validación Humana (y en qué casos).
Roles (People):
Define: Kill switch owner, Service Owner, SRE, Data Steward, Data policy owner.
Métricas & guardrails:
3 métricas obligatorias: Outcome / Efficiency / Safety
SLO: latencia p95 (segundos) + umbral.
Auditoría & reporte: genera y descarga el SDD (MD o PDF).
4) Entregables (A1)
SDD exportado (MD o PDF) desde la app.
Captura o transcripción de resultados del simulador para 2 presets.
Decisión final (máx. 150 palabras): modelo/pipeline elegido + trade-off explícito.
5) Checklist de calidad (estudiante)
Comparé al menos 2 presets con números.
El pipeline incluye auditoría; si no hay HITL, lo justifico y pongo mitigación.
Roles mínimos definidos (kill switch + data policy).
3 métricas + 1 SLO con umbral numérico.
El SDD tiene decisión final + riesgos/mitigaciones.
6) Guía de corrección (docente)
Respuesta esperada (pauta):
El alumno debe mostrar que un FCR bajo (Nano) puede elevar mucho el coste operativo.
Debe justificar una decisión de equilibrio: Pro con HITL selectivo (por severidad) suele ser defendible.
Errores comunes:
Optimizar solo €/tokens sin calcular coste total.
No definir kill switch ni auditoría.
Métricas vagas (“mejorar calidad”) sin umbral.
7) Rúbrica (100 puntos)
Planteamiento y supuestos (10)
Simulación y análisis comparativo (25)
Diseño del pipeline y coherencia (20)
Roles & gobernanza operativa (15)
Métricas + SLO + guardrails (15)
Calidad del SDD (claridad, trazabilidad) (10)
Riesgos y mitigaciones (5)
8) Cronograma sugerido (90–120 min)
10’ leer caso y fijar supuestos
25’ simulador (2–3 presets)
35’ wizard (pipeline + roles + métricas)
15’ reporte y revisión
10’ redacción decisión final
9) Riesgos frecuentes + mitigaciones
Riesgo: “Nano” reduce TI pero dispara SI → Mitigación: decidir por coste total + HITL selectivo.
Riesgo: falta de trazabilidad → Mitigación: auditoría/logs + runbooks.
Riesgo: escalado incontrolado → Mitigación: kill switch + SRE owner.

APP- 2 A1-B02 — HR/PeopleOps: “PII primero”
1) Enunciado
Supuesto/escenario: Diseñas un asistente IA para HR que responde sobre nómina, contratos, permisos y datos personales. El riesgo principal es PII (filtraciones, logs, accesos indebidos).
Tu tarea es diseñar un sistema con políticas y controles explícitos.
2) Datos de entrada (para el simulador)
Parámetro
Valor
Consultas/mes
3.000
Tokens por consulta (estimado)
1.100
Coste hora agente HR
30 €
AHT por rebote
18 min
Requisito
Prioridad a Safety/PII
Instrucción: compara Pro vs Ultra (y si incluyes Nano, justifica por qué sería aceptable).
3) Tareas en la app (paso a paso)
Simulador: correr 2 presets, reportar impacto en coste total.
Diseñador (pipeline obligatorio):
Auth + Filtro PII + RAG + Inferencia + Auditoría + Validación Humana
Justifica el orden (por qué PII antes de logs/inferencia).
Roles (People):
Data policy owner = Legal/HR
Kill switch owner = SRE o Service Owner (justifica)
Métricas & guardrails (mínimo):
Outcome: p.ej. FCR o tiempo de resolución
Efficiency: €/consulta
Safety: tasa fuga PII (o incidentes por 1.000 consultas)
SLO latencia p95 + umbral de alucinación
Reporte SDD + checklist final.
4) Entregables (A1)
SDD (MD/PDF) exportado
Resultado del simulador (2 presets)
Política de datos (máx. 10 líneas): qué se registra, qué no, y quién accede.
5) Checklist de calidad
Auth, Filtro PII y Auditoría incluidos.
HITL definido (cuándo interviene).
Métrica explícita de riesgo PII.
RBAC/roles mínimos descritos en SDD.
Decisión final coherente con “Safety first”.
6) Guía de corrección (docente)
Pauta:
Se penaliza fuerte ausencia de Filtro PII o Auditoría.
La defensa debe priorizar gobernanza (Policy/People) sobre “prompting”.
Errores comunes:
Confundir “RAG = seguro” (no lo es si logueas PII).
No asignar responsable de política de datos.
7) Rúbrica (100 puntos)
Planteamiento + sensibilidad PII (15)
Simulación comparativa (20)
Pipeline seguro (25)
Roles y ownership (15)
Métricas/guardrails (15)
Calidad del SDD y política de datos (10)
8) Cronograma sugerido (90–120 min)
15’ análisis de riesgos PII
20’ simulador (Pro vs Ultra)
40’ wizard (pipeline + roles + métricas)
20’ SDD + política de datos
9) Riesgos frecuentes + mitigaciones
PII en logs/prompts → minimización + filtro PII + auditoría.
Accesos excesivos → RBAC básico + revisión de permisos.
Respuestas “seguras” pero incorrectas → HITL para casos sensibles + umbrales.

A1-B03 — ITSM: “Triage y enrutado de incidencias”
1) Enunciado (para estudiantes)
Supuesto/escenario: Diseñas un sistema IA para clasificar y enrutar tickets ITSM (incidentes y solicitudes). Un error de enrutado aumenta SLA breach y retrabajo.
Objetivo: reducir tiempo de triage sin aumentar el coste total.
2) Datos de entrada (para el simulador)
Parámetro
Valor
Tickets/mes
6.000
Tokens por ticket
700
Coste hora agente L1
22 €
AHT por rebote (re-enrutado)
10 min
Condición
Priorizar latencia y eficiencia
Instrucción: compara Nano vs Pro y decide si “barato” compensa en triage.
3) Tareas en la app (paso a paso)
Simulador: Nano vs Pro (mínimo) y análisis de coste total.
Diseñador (pipeline recomendado):
Auth + (RAG opcional) + Inferencia + Auditoría
Validación Humana: define estrategia (p.ej. muestreo 10% o severidad alta).
Roles:
Service Owner ITSM, SRE owner, kill switch owner, data steward.
Métricas & guardrails:
Outcome: % triage correcto o FCR de enrutado
Efficiency: tiempo medio de triage o €/ticket
Safety: % tickets críticos mal clasificados
SLO latencia p95
Reporte SDD exportado.
4) Entregables (A1)
SDD (MD/PDF)
Tabla de comparación de 2 presets (copiada del simulador o resumida)
Regla de HITL (máx. 6 líneas): cuándo entra humano.
5) Checklist de calidad
Comparación Nano vs Pro con números.
Auditoría incluida.
HITL definido (muestreo o severidad).
Métrica de “error crítico” definida.
SLO latencia p95 con umbral.
6) Guía de corrección (docente)
Pauta:
Buenas soluciones: Pro con HITL por severidad y auditoría, o Nano con HITL agresivo si retrabajo es asumible.
Errores comunes:
No definir qué es “ticket crítico”.
No traducir error de clasificación a coste/impacto.
7) Rúbrica (100 puntos)
Planteamiento + definición de criticidad (15)
Simulación comparativa (25)
Pipeline + estrategia HITL (20)
Métricas y SLO (20)
Roles/gobernanza (10)
Calidad del SDD (10)
8) Cronograma sugerido (90–120 min)
10’ definición de criticidad + supuestos
25’ simulador (Nano vs Pro)
35’ wizard (pipeline + roles + métricas)
20’ SDD + regla HITL
9) Riesgos frecuentes + mitigaciones
Misrouting crítico → HITL por severidad + auditoría.
Optimizar coste TI → evaluar coste total.
Sin trazabilidad → logs/auditoría para post-mortem.
