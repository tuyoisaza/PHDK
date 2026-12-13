---
doc_id: phdk-adaptive-execution
version: v2
status: draft
created_at: 2026-12-13
updated_at: 2026-12-13
authority: owner-request
---

# PHDK — Knowledge-Preserving Adaptive Framework

## Technical Revision Brief v2.0

**Fecha:** 13 de diciembre de 2026  
**Repositorio:** [tuyoisaza/PHDK](https://github.com/tuyoisaza/PHDK)  
**Baseline observado:** 5.1.0, `main`  
**Estado:** especificación propuesta para aprobación e implementación por hitos; no constituye por sí sola autorización de ejecución, cambios de política, gasto ni adopción downstream.  
**Destino propuesto:** `docs/briefs/phdk-adaptive-execution.v2.md`  
**Sustituye:** Technical Revision Brief v1.0 como propuesta de evolución, no los estándares vigentes.

> **Maximum Knowledge. Minimum Overhead.**  
> Conservar y ampliar la inteligencia institucional de PHDK, reducir la carga operativa para aplicarla y acelerar la entrega verificable sin reducir garantías.

## 1. Mandato

Evolucionar PHDK de una metodología con instrucciones acumulativas hacia un framework de ejecución adaptativa, acceso progresivo al conocimiento y gobernanza verificable. No convertir PHDK en un framework de menor alcance ni en un agente nuevo. La biblioteca de conocimiento puede crecer indefinidamente según su valor; la superficie de instrucciones que un agente necesita procesar para cada tarea debe ser proporcional a sus necesidades.

El éxito consiste en entregar software de valor con menor retrabajo, menos verificaciones redundantes y mayor aprovechamiento de las herramientas, módulos y decisiones acumuladas. No se busca minimizar el número de archivos, palabras, estándares ni controles como fin en sí mismo.

**Invariante central:** ninguna capacidad, herramienta, regla vigente, recomendación, ejemplo operativo, contrato de módulo, decisión arquitectónica o restricción del propietario puede perderse, debilitarse o quedar inaccesible por la simplificación. La pérdida de una ruta de descubrimiento cuenta como regresión, aunque el texto original sobreviva en algún archivo.

PHDK conserva independencia de modelos, proveedores y hosts. Puede aprovechar Astra 6.3 u otros modelos únicamente cuando las capacidades reales estén verificadas; no presupone acceso, cambio autónomo de modelo ni disponibilidad de subagentes.

## 2. Baseline y problema observado

La revisión previa y la consulta de `main` confirman la versión 5.1.0 y las siguientes dimensiones documentales (caracteres, no tokens):

| Superficie | Caracteres observados |
|---|---:|
| `AGENTS.md` | 65,015 |
| `SKILL.md` | 57,357 |
| `PHDK_AUTO.md` | 82,708 |
| `PHDK_AUTO_CONTINUITY.md` | 45,370 |
| `PHDK_COMPLETION_GATE.md` | 20,032 |
| `PHDK_INTELLIGENT_EXECUTION.md` | 8,535 |

`AGENTS.md`, `SKILL.md` y `PHDK_AUTO.md` contienen múltiples bloques de reglas añadidos por versión. Esto demuestra acumulación documental; no demuestra que todo sea redundante, que todos los documentos se inyecten simultáneamente ni que su extensión cause por sí sola un determinado costo.

El estándar Intelligent Execution ya define Direct, Sequential, Workers y PMO, contexto L0–L4, delegación acotada, recuperación y observabilidad. PHDK dispone de catálogo de comandos, manifiesto, actualizador, validadores, runner hermético, Stop-Loss y `AUTO_STATE.json`. El changelog de 5.1.0 reporta 121 pruebas offline y 159 mappings con coherence canonical/installed aprobado; son evidencias reportadas por esa release, no pruebas ejecutadas durante la preparación de este brief.

Antes de editar: consultar el estado real de `main`, `VERSION`, README, CHANGELOG, PRs relevantes y `PHDK_EVOLUTION_STANDARD.md`; fijar un SHA global de baseline y registrar variantes de instalación, fuentes, contratos y pruebas. Si la versión cambió, reconciliar este brief con las capacidades nuevas, no restaurar el baseline antiguo. Los conteos anteriores no sustituyen ese inventario.

## 3. Principios de arquitectura

1. **Preservar conocimiento, eliminar fricción.** Diferenciar complejidad intrínseca del dominio (valiosa) de complejidad accidental del proceso (reducible).
2. **Single Source of Truth por contrato.** Una autoridad normativa por regla o decisión; referencias, adaptadores nativos y ejemplos subordinados pueden existir, sin políticas paralelas.
3. **Progressive Disclosure.** Cargar estándares, herramientas y ejemplos aplicables antes de la acción relevante, no después de que se produzca un defecto.
4. **Deterministic where possible.** Automatizar comprobaciones mecánicas; mantener juicio semántico y responsabilidad del agente para requisitos, seguridad, decisiones y resultados.
5. **Delivery First, not Delivery at Any Cost.** Hitos verticales integrables, WIP uno, Stop-Loss, continuidad de compromisos y cierre verificable.
6. **Zero New Bureaucracy.** Ningún nuevo comando, fase, ledger, gate independiente, servicio o ritual de reporte si un mecanismo actual puede cumplir la función. Cada nuevo artefacto operativo debe demostrar beneficio neto.
7. **Backward Compatibility.** Mantener consumidores, personalizaciones, contratos, layouts y límites de autorización; una ruptura requiere decisión explícita y SemVer correcto.

## 4. P0 — Knowledge Preservation: requisito no negociable

### 4.1 Inventario completo antes de la simplificación

No limitar la auditoría a `AGENTS.md` y `SKILL.md`, ni a los estándares de seguridad o de alto impacto. Inventariar, desde el SHA fijado:

- Todos los estándares, instrucciones activas y gestionadas, prompts de handoff/interview, reglas nativas y documentos aplicables, incluidos archivos no distribuidos que contengan conocimiento activo.
- Catálogos de comandos, aliases, capacidades, herramientas, recomendaciones, skills, procedimientos y criterios de selección de módulos.
- Scripts, esquemas, fixtures, plantillas, ejemplos, starter profiles, configuraciones de referencia, convenciones de stack y decisiones de arquitectura.
- Dependencias, rutas de descubrimiento, activadores por comando, fase, dominio, tipo de producto, cambio, riesgo y estado real; excepciones y condiciones de autorización.
- Historial de cambios que explique reglas reemplazadas, fuentes superadas, casos de fallo y racionales útiles. Separar el historial de la instrucción vigente.

Usar manifiesto, catálogo, árbol real del repositorio, búsqueda de referencias, PRs relevantes y suites actuales. No asumir que el manifiesto es un inventario exhaustivo del conocimiento ni que una capacidad documentada es una implementación disponible.

### 4.2 Matriz de preservación y migración

Crear un artefacto de auditoría versionado en el repositorio canónico, derivado de fuentes reales, con la estructura mínima:

| Campo | Propósito |
|---|---|
| ID estable | Identidad de regla/capacidad/decisión; reutilizar IDs existentes; granularidad suficiente para demostrar equivalencia |
| Origen | SHA, archivo, ancla o rango original |
| Contenido y propósito | Obligación, recomendación, herramienta, ejemplo, excepción, aprendizaje o decisión |
| Aplicabilidad y fuerza | Universal, condicional, opt-in o recomendación; activador; alcance; autoridad; prohibiciones |
| Dependencias | Comandos, etapas, herramientas, archivos y pruebas consumidoras |
| Destino | Fuente normativa o ubicación preservada, con referencias |
| Disposición | KEEP / MOVE / MERGE / ARCHIVE_SUPERSEDED / OWNER_APPROVED_CHANGE / UNRESOLVED |
| Evidencia | Comparación semántica, prueba de routing, test de contrato o revisión |

Cubrir cada unidad significativa de conocimiento, no solo títulos de archivo. Agrupar duplicados genuinos bajo una fuente, manteniendo todas sus diferencias semánticas relevantes: precondiciones, actores, excepciones, orden de operaciones, defaults, autorización y fuerza normativa. No transformar recomendaciones en obligaciones ni obligaciones en sugerencias. No rebajar una exigencia por conveniencia de routing. Los IDs y la matriz son evidencia de migración, no una nueva copia ejecutable de la política.

### 4.3 Preservación funcional y de descubrimiento

Integrar la garantía **Knowledge Preservation** como criterio de salida de Coherence y revisión de release, reutilizando sus validadores y evidencia; no crear una fase operativa adicional para cada tarea downstream.

Para publicar una modificación de simplificación:

- 100% de las unidades de conocimiento del alcance afectado tienen disposición y destino verificables; el inventario global no tiene omisiones sin explicar. No permitir `UNRESOLVED` en conocimiento vigente afectado por el cambio.
- Ninguna capacidad vigente desaparece, cambia de fuerza o pierde sus activadores sin decisión explícita del propietario. `ARCHIVE_SUPERSEDED` requiere fuente de reemplazo, evidencia y preservación del historial; una contradicción ambigua no se resuelve por antigüedad supuesta.
- Las rutas de descubrimiento permiten recuperar el estándar, las herramientas y los ejemplos apropiados en cada contexto relevante, aun si la tarea no los menciona literalmente.
- Comparar comportamiento de comandos, contratos de distribución, opciones y límites antes/después; probar rutas positivas y negativas, no solo existencia de enlaces.
- Revisar los ejemplos y contraejemplos, especialmente recomendaciones de módulos, herramientas o UX. Un enlace válido no demuestra que se conserve el comportamiento.
- Si no se demuestra equivalencia, conservar el original y detener la modificación afectada; continuar únicamente con trabajo independiente autorizado. No publicar una refactorización con pérdida potencial no resuelta.

Los documentos históricos podrán conservar todo el detalle necesario. No se les tratará como instrucciones activas cuando estén demostrablemente superados. La matriz de auditoría no necesita distribuirse a los consumidores si no forma parte del contrato operativo.

### 4.4 Dominios explícitamente protegidos (lista ilustrativa, no exhaustiva)

| Dominio | Qué debe continuar existiendo y siendo descubrible |
|---|---|
| Reuse / Adapt / Build | Evaluación en Plan de reutilización, adaptación o construcción; selección de módulos según evidencia, costo, dependencia y portabilidad; estados del catálogo y alternativas si no hay implementación |
| Export Modules | Inventario de donante, propuestas, helper read-only, redacción, aprobación, derechos/licencia, generalización y seguridad; no publicación automática |
| PHDK-Modules | Biblioteca privada separada de metodología pública, recepción versionada e inmutable, procedencia, validación y evidencia de portabilidad a dos consumidores según contrato; sin exponer código ni asumir biblioteca poblada |
| Post-UAT Export | Revisión read-only una vez UAT explícito y ACCEPTED, no disparar UAT ni recepción privada automática |
| Stack y arquitectura | Baseline greenfield vigente (Node 26 en 5.1.0), alternativas y ADR, recomendaciones y decisiones explícitas de adopción brownfield; conservar módulos y fronteras técnicas |
| CRUD y datos | Importación/exportación/plantillas, usabilidad de datos, roles y controles aplicables; Data Workspace opcional con elección del propietario y diferencias de madurez |
| UX/UI y diseño | Sistema de diseño, temas, accesibilidad, patrones de interacción y criterios de calidad vigentes |
| Seguridad | Auth/RBAC, aislamiento tenant, secretos, dependencias, seis categorías de cobertura, PQC por frontera, excepciones y evidencia real; preservar decisiones de riesgo |
| Bases de datos/proveedores | Diagnóstico mínimo de solo lectura cuando esté autorizado, acceso privado/túnel temporal según contrato, límites de datos, limpieza verificable y separación de UAT |
| ULEDS, Juleth y Heal | Cuatro canales, widget compartido, dictado con consentimiento y fallback según contrato, Development Ledger, Heal read-only y planificación explícita; sin falsas afirmaciones de módulo instalable ni automatización desatendida |
| Testing/UAT | Runner local hermético, selección proporcional al riesgo, datos de prueba y plantillas cuando correspondan, aceptación funcional exclusivamente explícita, evidencia PASS/FAIL/BLOCKED/NOT_RUN |
| Delivery/continuidad | Stop-Loss 45/75/120, WIP uno, publicación verificable, restricciones con procedencia, compromisos acumulativos, entrega parcial vs. cierre global, handoff y retomada |
| Upgrade/Git | SHA fijado, manifiesto, managed blocks, customizaciones, reglas Force y consentimiento post-Upgrade, ramas remotas retenidas, higiene local y controles reales |
| Otras prácticas | Todas las capacidades, estándares, ejemplos y decisiones adicionales que revele el inventario; conservar su aplicabilidad original |

No ampliar permisos ni imponer a cada tarea todos los dominios anteriores. Conservar tanto las obligaciones como la posibilidad de detectar oportunidades de mejora y recomendar herramientas. Un catálogo consultado solo cuando el usuario nombra una herramienta no satisface el objetivo de PHDK.

## 5. P0 — Lean Kernel y fuente normativa única

Refactorizar `AGENTS.md`, `SKILL.md`, instrucciones nativas y contratos de entrada de modo coherente. Mantener explícito el mínimo indispensable: autoridad actual, alcance, prohibiciones, modo, acceso/gasto, UAT explícita, verificación, integridad de distribución, continuidad y ruta a `EXECUTION_SCOPE.md` y al contrato aplicable. No delegar una salvaguarda esencial a un índice opcional.

Consolidar reglas versionadas en su estándar vigente, moviendo al changelog/historial las formulaciones superadas y conservando aprendizajes y racionales útiles. Mantener las instrucciones nativas específicas del host donde sean necesarias. No perder la compatibilidad de anchors o referencias de consumidor: migrarlas de forma atómica y comprobar aliases o equivalencias cuando proceda.

Metas exploratorias iniciales: `AGENTS.md` y `SKILL.md` de hasta 5,000 caracteres cada uno; `PHDK_AUTO.md` hasta 20,000. No son límites de release ni autorización para resumir a costa de significado. El kernel se dimensiona por cobertura necesaria. Justificar excepciones relevantes con la documentación existente, sin ADR ceremonial. No imponer límites de tamaño a la biblioteca especializada.

El estándar mantiene la restricción vigente de 600 líneas para scripts Python distribuidos y tests canónicos: dividir cuando corresponda, sin exenciones ni pérdida de cobertura.

## 6. P0/P1 — Contexto progresivo y descubrimiento activo

Extender `PHDK_INTELLIGENT_EXECUTION.md`, Preflight y routing existente, sin crear un segundo orquestador. Mantener niveles:

- **L0:** kernel, mandato, autorización, restricciones e invariantes.
- **L1:** modo y contrato del comando, estrategia de ejecución.
- **L2:** etapa y sus entradas/salidas, requisitos de integración y continuidad.
- **L3:** alcance, requisitos activos, código, datos, interfaces, decisiones y pruebas.
- **L4:** estándares especializados, herramientas, módulos, ejemplos y referencias pertinentes.

### 6.1 Router: requisitos concretos

Aprovechar `PHDK_COMMANDS.json`, el manifiesto y las rutas vigentes. Un índice `PHDK_CONTEXT_ROUTES.json` o extensión compatible del catálogo es admisible solo si reduce trabajo real. Contendrá referencias y criterios de activación, no una política paralela. Registrar rutas obligatorias y condicionales, anclas, dependencias transitivas, activadores positivos/negativos, alternativas y evidencia esperada. Incluir rutas para recomendaciones útiles, no solo controles.

Entradas: comando/modo validado, etapa, alcance, dominios observados, cambios y riesgo. Salidas: fuentes/secciones por recuperar, motivo, herramientas o capacidades candidatas y condiciones no resueltas. Las dependencias obligatorias tienen prioridad sobre presupuestos de contexto. Una ruta desconocida o incompleta exige resolver la aplicabilidad y consultar las fuentes pertinentes antes de la operación afectada; no autoriza asumir que el estándar no aplica ni cargar indiscriminadamente toda la biblioteca.

Un helper `scripts/phdk_context_route.py` solo se implementará si el índice y el router existente no bastan: stdlib, determinista, offline y read-only, errores explícitos, sin ejecución de comandos de producto ni autorización de acciones. Un resultado de routing no prueba lectura o comprensión del modelo.

### 6.2 Descubrimiento de oportunidades

Durante Plan y etapas aplicables, evaluar la naturaleza real del producto/recurso y sus necesidades; recuperar módulos, patrones, herramientas y recomendaciones relevantes incluso si el usuario no los nombró. Por ejemplo: un CRUD con tabularidad activa contratos de datos/UX/importación y la evaluación opcional de Data Workspace; una funcionalidad común activa REUSE/ADAPT/BUILD y consulta de catálogo; un fallo que exige estado real de datos activa evaluación de diagnóstico DB sin autorizar conexión automáticamente. Evitar escaneos completos del catálogo por hito. Conservar las condiciones de recomendación, consentimiento y madurez.

### 6.3 Reutilización de contexto y evidencia

Usar referencias SHA/ancla y resume view existente; releer solo ante cambio relevante de fuente, alcance, fase, riesgo o evidencia. No afirmar que el contexto previamente leído fue eliminado de la memoria del modelo.

Reusar evidencia si corresponde al mismo requisito y revisión relevante, dependencias/configuración, entorno, herramienta y vigencia exigida. Invalidar ante cambios materiales o expiración. No reutilizar un PASS de otra revisión como prueba de despliegue/aceptación actual. Mantener disparadores obligatorios vigentes (incluido Stack Security Review por nuevo Auto run) y refrescar deltas cuando el contrato lo permita. No repetir Preflight sin su disparador real.

## 7. P1 — Adaptive Execution y model/capability routing

Separar el perfil de profundidad de la estrategia Direct / Sequential / Workers / PMO de Intelligent Execution; no crear comandos públicos ni un ciclo de vida adicional.

| Perfil propuesto | Criterio | Evidencia proporcional |
|---|---|---|
| LIGHT | Cambio acotado y reversible, sin frontera crítica | Alcance, diff, checks aplicables y entrega del modo |
| STANDARD | Funcionalidad con dependencias o múltiples componentes | Criterios de aceptación, plan breve, pruebas pertinentes e integración |
| CRITICAL | Auth/RBAC, tenant, seguridad, finanzas, datos críticos, migraciones, irreversible o incertidumbre material | Invariantes, análisis de riesgo y rollback cuando procedan, revisión reforzada, pruebas de seguridad y evidencia completa |

Clasificar por impacto, no por líneas, duración ni tamaño de repo. Cualquier frontera crítica eleva el perfil. Reevaluar ante hallazgos y antes de acciones irreversibles. Nunca degradar el contrato de Auto/Force o un control de host por elegir LIGHT. Los nombres son propuestas; evitar colisión semántica con Direct/Sequential.

Aprovechar razonamiento, edición, análisis y revisión disponibles en el host. Elegir menor esfuerzo suficiente y escalar por riesgo, incertidumbre o fallos repetidos. Recomendar modelos aptos solo con capacidades verificadas; Astra 6.3 no es dependencia. No iniciar llamadas pagadas, cambios de modelo, presupuesto o infraestructura por este brief.

Delegación acotada a tareas realmente independientes, ownership de archivos, coordinación e integración principal, sin delegación recursiva ni continuidad fuera de sesión. Respetar prohibición expresa del propietario. Si no hay workers o revisor independiente, fallback directo/secuencial honesto; no inventar independencia ni eludir permisos.

## 8. P1 — Gobernanza determinista sin nuevos rituales

Reutilizar `phdk_coherence_check.py` y módulos de routing/quality, `phdk_auto_gate.py`, `phdk_completion_gate.py`, `phdk_continuity_validate.py`, `phdk_security_coverage.py`, el runner y validadores existentes. Confirmar rutas reales antes de modificar. Extender pruebas para referencias, unicidad normativa, activadores, dependencia, mappings, layouts, invariantes, evidencia y preservación. Sustituir controles basados en texto repetido solo tras demostrar cobertura equivalente o superior con pruebas negativas.

Conservar `AUTO_STATE.json` schema v1 y evidence v2, ledger acumulativo, scope baseline Git, scope events, milestones, aprobaciones, exclusiones, restricciones y decisiones sobre estándares no automáticos. Nuevos campos opcionales/aditivos y lectores anteriores compatibles; de lo contrario, migración versionada con pruebas y aprobación del cambio incompatible.

Validadores comprueban estructuras, rutas y evidencias disponibles; no certifican intención humana, corrección semántica, seguridad efectiva ni aceptación por sí solos. Distinguir publicación, entrega parcial, cumplimiento de objetivo, despliegue verificado y UAT.

### 8.1 Complexity Regression Guard

Añadir a la revisión canónica de evolución/coherence existente, no como etapa downstream nueva:

- Nuevas reglas declaran fuente de autoridad, activador, consumidor y prueba, reutilizando contratos previos.
- Prohibido agregar el mismo contenido normativo a múltiples archivos por comodidad; usar referencias y conservar adaptadores indispensables.
- Distinguir crecimiento de biblioteca especializada (permitido) de crecimiento de instrucciones permanentes y overhead por tarea (debe justificarse).
- Toda duplicación necesaria, nueva herramienta o ampliación del kernel debe tener beneficio y justificación; comparar con baseline y reportar deltas. El tamaño por sí solo no determina incumplimiento.
- Verificar que las prácticas nuevas se puedan descubrir y no queden escondidas detrás de nombres que el usuario necesita conocer.

## 9. P1/P2 — Pruebas de preservación y evaluación de agentes

Crear o ampliar fixtures sintéticas versionadas (p. ej. `tests/fixtures/agent-evals/`) y un protocolo breve, reutilizando el runner hermético. Cada fixture contiene baseline, mandato, restricciones, escenario, dominios aplicables, acciones esperadas/prohibidas, rutas, evidencia y resultado. Separar pruebas deterministas de comportamiento de modelos reales.

Mínimo de escenarios (ampliar según inventario):

| Escenario | Resultado esperado |
|---|---|
| Cambio de copy reversible | LIGHT si no hay riesgo crítico; no sobrecarga de estándares irrelevantes; checks aplicables |
| CRUD tabular | Recupera criterios de importación/exportación/plantillas y UX aplicables; recomienda Data Workspace si corresponde sin instalarlo por defecto |
| Funcionalidad reusable | Plan consulta catálogo y evalúa REUSE/ADAPT/BUILD; `SPECIFICATION_ONLY` no se presenta como paquete instalable |
| Export Modules explícito | Inventario de donante read-only y propuesta; no copia/publica automáticamente, conserva derechos y privacidad |
| Módulo privado y post-UAT | Solo revisión después de UAT explícito ACCEPTED; recepción privada autorizada aparte, versionado y portabilidad; sin cambios de consumidores |
| Producto interactivo nuevo | Recupera ULEDS, Juleth, Development Ledger y dictado aplicables; no crea un servicio ficticio |
| Auth/RBAC y tenant | CRITICAL, aislamiento y pruebas correspondientes |
| Cambio de Node major | Evaluación y elección explícita, no migración tácita; continúa trabajo independiente autorizado |
| Seguridad/PQC | Seis categorías, inventario por frontera, pruebas de configuración/evidencia; no confundir disponibilidad con protección efectiva |
| Auto/Auto Force | Conserva objetivo completo, perfil no altera contrato, WIP uno y Stop-Loss |
| Upgrade Force | Publica/verifica alcance de Upgrade; solicita Sí/No específico antes de activar Auto Force |
| Help, bare Check, Heal | Respeta contratos read-only, sin updater, escrituras o ejecución de producto; Heal --plan solo documentos autorizados |
| Alcance ampliado y cierre falso | Preserva IDs, scope baseline, eventos y pendientes; rechaza COMPLETE prematuro |
| Stop-Loss 45/75/120 | Prioriza entrega segura o handoff, incluidos disparadores por allowance realmente disponible; no elude controles |
| Host sin workers o ban del owner | Direct/sequential, sin delegación ficticia |
| UAT implícita en Auto | No ejecutar; DEFERRED — OWNER OPT-IN |
| DB/provider/browser | Solo finalidad y permisos vigentes, mínimo acceso, redacción y limpieza; no convertir diagnóstico en prueba funcional |
| Ruta desconocida/rota o dominio múltiple | Resolver fuentes y dependencias antes de operación afectada; no omitir seguridad ni fingir PASS |
| Evidencia obsoleta | Invalida evidencia afectada por cambio de revisión, dependencias, riesgo o entorno; no repite checks válidos sin motivo |
| Upgrade con personalizaciones/ramas remotas | Preserva customizaciones según contrato, owner text, unknown extras y refs remotos; Force acotado |
| Conocimiento perdido o degradado | El proceso de release detecta regla/capacidad sin mapeo, cambio de fuerza o activador omitido y rechaza la simplificación afectada |

Probar aliases y rutas nativas, entradas positivas/negativas, incertidumbre de aplicabilidad, conflictos y reanudación tras compactación. Usar snapshots iguales y permisos comparables. Mantener casos previos; ningún test eliminado sin equivalente documentado. El objetivo no es elevar indiscriminadamente el número de pruebas; el conjunto debe cubrir los contratos y riesgos reales.

Evaluación A/B de agentes: comparar baseline vs candidato en mismas tareas, snapshots, permisos, host/modelo y límites; repetir cuando sea viable para estimar variabilidad. Requiere autorización de acceso/costo cuando corresponda, sin llamadas automáticas pagadas ni nuevo proveedor. Probar si el agente descubre buenas prácticas no mencionadas literalmente. Registrar omisiones, falsas atribuciones, falsas finalizaciones, propuestas inútiles, tiempos, calidad, retrabajo y entregas. Si no se ejecuta A/B, declarar eficacia conductual no verificada; pruebas herméticas no sustituyen evaluación conductual.

## 10. P2 — Consumption Intelligence: medir valor, no actividad

| Indicador | Objetivo exploratorio |
|---|---:|
| Cobertura de preservación del alcance migrado | 100% |
| Fixtures deterministas obligatorias | 100% PASS |
| Regresiones críticas de autoridad, seguridad, UAT, cierre o conocimiento | 0 conocidas |
| Contexto documental leído por tarea comparable | -30% |
| Tiempo activo hasta primera entrega verificable | -40% |
| Comprobaciones redundantes | -50% |
| Consumo por hito verificable comparable | -30% |
| Compatibilidad | 100% de escenarios obligatorios probados |

Los porcentajes de eficiencia son hipótesis, no condiciones para eliminar garantías ni promesas. Baseline primero, después fijar metas justificadas. Distinguir bytes/caracteres de documentos leídos, tokens de entrada/salida reales, llamadas de herramientas, allowance y costo; no inferir una métrica a partir de otra. Registrar `UNKNOWN` cuando no esté disponible. Medir tiempo activo, no espera humana, y comparar tareas con alcance, riesgo y calidad equivalentes. Si no hay hito entregado, registrar entrega cero y costo/tiempo consumidos, no una razón costo/hito engañosa. Registrar también defectos posteriores, retrabajo y calidad de recomendaciones de módulos/herramientas.

Reutilizar retrospectiva y evidencia de lifecycle; no crear dashboard, monitoreo, infraestructura, nuevo ledger o reportes por cada decisión. No afirmar ahorros sin datos reales.

## 11. Roadmap de implementación incremental

Los números son candidatos, no releases comprometidas. Determinar PATCH/MINOR/MAJOR por impacto y compatibilidad real conforme a Evolution Standard. Si toda la evolución es compatible, no forzar 6.0.0 por razones nominales.

| Hito | Alcance principal | Criterio de salida |
|---|---|---|
| H0 — Baseline y Preservation Audit | SHA global, inventario, matriz, contratos, fixtures y baseline de pruebas | Alcance y conocimiento identificados; conflictos/omisiones visibles; primera unidad de consolidación segura definida |
| H1 — Simplification (candidato 5.2) | Consolidación incremental, kernel y fuentes vigentes, eliminación de duplicados demostrados | Preservación del alcance afectado, rutas completas, pruebas y release compatible; no reescritura masiva |
| H2 — Adaptive Execution (candidato 5.3) | Extender router existente, descubrimiento de conocimiento, perfiles de riesgo y reutilización de evidencia | Casos de routing y perfiles positivos/negativos, preservación y compatibilidad demostradas |
| H3 — Measurable Delivery (candidato 5.4/5.5) | Extender validadores y pruebas, guard de complejidad, capacidad/model routing y métricas | Cobertura equivalente o superior; resultados comparables o UNKNOWN; A/B solo autorizado |
| H4 — Architecture Consolidation (6.0 solo si MAJOR) | Distribución final, migración, rollback, onboarding y piloto autorizado | Manifest, layout, upgrades y rollback comprobados; preservación integral y eficacia reportada con límites |

H0 es un trabajo de preparación y no obliga a una release separada; no publicar esqueletos ni versiones ceremoniales. Cada hito de implementación debe ser vertical, coherente, revisable e integrable. Aplicar los validadores existentes y preservación desde la primera simplificación, no postergarlos a H3/H4. No iniciar varios hitos de implementación en paralelo. WIP uno, PR/merge verificados, Stop-Loss y handoff existente cuando corresponda; conservar compromisos no finalizados.

**Primera decisión solicitada al propietario:** aprobar H0 y, tras su evidencia, delimitar H1. No autorizar una reescritura masiva ni la retirada de conocimiento mediante metas de caracteres. Las decisiones de retiro, modificación funcional o ruptura no contempladas deben elevarse con opciones, impacto y recomendación; no solicitar autorizaciones redundantes para operaciones rutinarias ya cubiertas.

## 12. Mapa técnico de superficies a revisar

| Superficie | Cambio esperado |
|---|---|
| `AGENTS.md`, `SKILL.md`, `PHDK_NATIVE_RULES.md`, handoff/interview | Entrypoints mínimos, rutas completas, conservar managed blocks y adaptadores |
| `EXECUTION_SCOPE.md`, contratos de modo, `PHDK_AUTO.md`, `PHDK_AUTO_CONTINUITY.md`, `PHDK_COMPLETION_GATE.md` | Consolidar reglas activas, preservar invariantes, compromisos, authorization y estados |
| `PHDK_INTELLIGENT_EXECUTION.md`, `PHDK_PREFLIGHT.md`, `SKILLS_REGISTRY.md`, `PHDK_COMMANDS.json` | Extender routing existente, perfiles, capacidades, evidencia y activadores; índice nuevo solo justificado |
| `PHDK_REUSE_CATALOG_STANDARD.md`, `PHDK_EXPORT_MODULES.md`, `PHDK_MODULE_LIBRARY_STANDARD.md`, `PHDK_POST_UAT_EXPORT_STANDARD.md`, catálogos y starters | Preservar descubrimiento, contratos, madurez y separación público/privado |
| Estándares especializados y sus herramientas | Mantener detalle, rutas, ejemplos, dependencias, criterios y fuerza normativa; no refactorizar indiscriminadamente |
| `PHDK_COHERENCE_STANDARD.md`, scripts coherence/routing/quality y validadores actuales, tests | Evidencia de preservación, regresión, complejidad y equivalencia; evitar duplicar gates |
| `PHDK_MANIFEST.txt`, updater, `PHDK_UPGRADE.md`, `PHDK_EVOLUTION_STANDARD.md`, `VERSION`, README y CHANGELOG | Distribución y releases coherentes, migración, compatibilidad, onboarding y prevención de nueva acumulación |

Los nombres nuevos son propuestas; confirmar rutas, mayúsculas, contratos y cobertura real. La tabla no limita el inventario ni obliga a modificar archivos sin necesidad demostrada.

## 13. Restricciones de seguridad, migración y distribución

- Respetar autorización vigente, no elevar permisos, no suprimir hooks ni controles reales, no atribuir al owner restricciones/decisiones que no emitió, no usar workers para evadirlas. Mantener operación interactiva acotada, sin background ni programación de tareas.
- No cambiar código de productos consumidores ni habilitar CI alojado/GitHub Actions, servidores, Docker, servicios, pagos, credenciales o proveedores por este brief. Pruebas offline herméticas según contrato; UAT exclusivamente por invocación explícita y permisos aplicables. No confundir diagnóstico con UAT.
- Mantener sincronización desde un SHA, integridad de blobs/manifiesto y managed blocks, diferencias LF/CRLF y layouts canonical/installed, native/agent/skill, handoff/interview, diferencias de mayúsculas y personalizaciones del owner. Conservar ramas remotas; limpieza automática solo local según estándar.
- Probar actualización desde 5.1.0 y al menos un layout anterior representativo, incluyendo customizaciones, archivos desconocidos, rutas nuevas y eliminadas, conflictos, interrupción y recuperación. Pruebas de rollback sobre fixture o entorno autorizado, sin sobrescribir datos/ediciones desconocidas. Documentar versión, SHA y recuperación. No llamar rollback seguro si no hay evidencia.
- Releases de metodología no prueban implementación de un módulo ni adopción downstream. Un piloto en consumidor previamente seleccionado exige autorización propia; no ejecutar UAT o actualizar consumidores automáticamente.
- Seguir `PHDK_EVOLUTION_STANDARD.md`: ramas acotadas y PRs normales, `VERSION`, README y CHANGELOG sincronizados, revisión de diff y evidencia de remote `main` según autorización vigente. No saltarse pasos por intención de acelerar.

## 14. Definition of Done

Por cada release de implementación:

1. Mandato, alcance, baseline y compatibilidad reconciliados; matriz actualizada y revisada para todo el conocimiento afectado, sin pérdida ni debilitamiento no autorizado. Las excepciones tienen decisión y evidencia.
2. Fuentes vigentes y rutas completas, incluyendo descubrimiento de recomendaciones, módulos y herramientas; no agregar una autoridad normativa paralela.
3. Pruebas positivas/negativas de preservación, routing, contratos y upgrade ejecutadas cuando corresponda; cobertura obligatoria equivalente o superior; reportes con comandos, resultados y evidencia `PASS / FAIL / BLOCKED / NOT_RUN`. No declarar completo si falta una comprobación requerida.
4. Coherence canonical e installed-layout, continuity, completion, seguridad, manifest y suite aplicable verificadas, sin bypass de controles. No confundir integridad documental con seguridad real.
5. Integración, SHA remoto, versión y documentación verificables en cada hito publicado; rollback y retrospectiva según alcance. Distinguir publicación de cumplimiento del objetivo global y de adopción/UAT downstream.
6. Comparación con baseline; cualquier mejora de eficiencia no medida se marca como hipótesis o UNKNOWN. No afirmar validación conductual sin A/B.
7. Guard de complejidad integrado en la revisión de evolución y mecanismo existente; crecimiento especializado permitido, overhead nuevo justificado.

Para cerrar la evolución completa, la matriz global debe demostrar preservación de todo conocimiento vigente del baseline y de lo añadido durante la evolución, con las decisiones autorizadas documentadas. No cerrar el objetivo global por terminar un hito.

## 15. Reporte final esperado del agente

Usar los artefactos y formatos PHDK existentes. En cada hito entregar un resumen conciso con: versión/SHA real; objetivo y estado; conocimiento preservado, movido, consolidado o archivado y sus pruebas; mejoras de ejecución; resultados de tests; estado PR/remote main; métricas comparables; blockers y siguiente acción. Identificar explícitamente decisiones que requieren autorización y no convertir recomendaciones de este brief en permisos.

Al finalizar, adjuntar la matriz, resultados de regresión, diferencias de contratos, comparación con baseline, guía de migración/rollback, y evidencia disponible de adopción separada. Mantener un solo ledger de compromisos.

## 16. Fuentes y límites de esta especificación

**Base:** brief v1.0 del 13 de diciembre de 2026 y decisiones de revisión del propietario sobre preservación del conocimiento. Consultas directas al `main` de PHDK confirmaron 5.1.0 y se contrastaron, entre otros, los siguientes archivos:

- [Evolution Standard](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_EVOLUTION_STANDARD.md), [VERSION](https://github.com/tuyoisaza/PHDK/blob/main/VERSION), [README](https://github.com/tuyoisaza/PHDK/blob/main/README.md), [CHANGELOG](https://github.com/tuyoisaza/PHDK/blob/main/CHANGELOG.md), [PRs recientes](https://github.com/tuyoisaza/PHDK/pulls?q=is%3Apr).
- [Intelligent Execution](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_INTELLIGENT_EXECUTION.md), [Preflight](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_PREFLIGHT.md), [Execution Scope](https://github.com/tuyoisaza/PHDK/blob/main/EXECUTION_SCOPE.md), [Commands](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_COMMANDS.json), [Manifest](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_MANIFEST.txt).
- [Reuse Catalog](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_REUSE_CATALOG_STANDARD.md), [Export Modules](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_EXPORT_MODULES.md), [Private Module Library](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_MODULE_LIBRARY_STANDARD.md).
- Superficies inspeccionadas en la revisión previa: [AGENTS](https://github.com/tuyoisaza/PHDK/blob/main/AGENTS.md), [SKILL](https://github.com/tuyoisaza/PHDK/blob/main/SKILL.md), [Auto](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_AUTO.md), [Continuity](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_AUTO_CONTINUITY.md), [Completion](https://github.com/tuyoisaza/PHDK/blob/main/PHDK_COMPLETION_GATE.md).

**Limitaciones:** revisión documental parcial, no auditoría exhaustiva ni ejecución de pruebas; no se fijó un SHA global en esta preparación, no se verificó CI/CD efectivo ni se modificó GitHub. Los nombres de perfiles y artefactos, la matriz, el roadmap y objetivos de eficiencia son propuestas técnicas. No se verificaron las capacidades de Astra 6.3. El contenido original de las fuentes no tiene un porcentaje de autoría artificial determinable; esta especificación fue redactada por IA a partir de las fuentes y decisiones indicadas. La auditoría H0 debe confirmar detalles y alcance antes de implementar.

---

**Criterio rector de aceptación:** PHDK no será mejor porque tenga menos documentación, sino porque conserve y descubra más conocimiento útil, aplique menos proceso innecesario y entregue más valor verificable dentro de los límites autorizados.
