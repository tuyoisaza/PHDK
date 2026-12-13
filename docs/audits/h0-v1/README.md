# H0 · Auditoría de preservación del conocimiento

**13 de diciembre de 2026 · PHDK v5.1.1 → v5.1.2 · Evidencia canónica, sin distribución de la matriz.**

Se conservan los 319 archivos de [main en 350246ba0ddbfecf04f51a028229670836fdb1db](https://github.com/tuyoisaza/PHDK/tree/350246ba0ddbfecf04f51a028229670836fdb1db). La primera consolidación propuesta afecta exclusivamente al descubrimiento de Help. Ninguna regla se ha movido, fusionado, retirado ni reclasificado. H0 permite saber qué comparar antes de hacerlo. No demuestra que un agente vaya a recuperar cada regla.

## Cómo encontrar una obligación y comprobar su destino

1. [Catálogo](catalog.tsv) conserva los identificadores, activadores, efectos y destinos de los 27 comandos, tres alias y siete starters. Buscar, por ejemplo, `PHDK browser allow` lleva a `PHDK browser on` y a su contrato de transporte limitado. No otorga permiso para probar una aplicación.
2. [Fuentes](sources.tsv) asocia cada ID a su ruta, blob Git, papel, destino instalado bajo `phdk-standards/`, referencias de salida y entrada y pruebas que la mencionan. El guion largo significa sin mapping en el manifiesto. No descarta instalación por adaptador o uso canónico.
3. [Matriz](matrix.tsv) desciende al párrafo, punto de lista, fila, bloque de datos, clase, función, caso o archivo binario. Cada ID congela el identificador de fuente y línea inicial **del baseline**. Conservarlo al modificar el destino. En H0 `KEEP / same` significa la misma ruta y el mismo contenido original, con los deltas editoriales documentados abajo. Las líneas se refieren siempre al SHA original. Para leer F005.51 usar [AGENTS.md L51–52](https://github.com/tuyoisaza/PHDK/blob/350246ba0ddbfecf04f51a028229670836fdb1db/AGENTS.md#L51-L52) junto con su encabezado, contrato y excepciones.
4. El asunto abreviado facilita buscar. Los signos son pistas léxicas acumulables en inglés. `!` requisito, `-` restricción, `?` condición u orden, `+` recomendación o valor por defecto, `~` opción, `@` autoridad. El texto íntegro del rango, su contexto y los contratos enlazados conservan fuerza, actores y propósito. Una fila sin signo no está exenta. Las referencias se detectaron por ruta, nombre, variante instalada o módulo Python sin distinguir mayúsculas. Pueden incluir homónimos o referencias históricas y omitir relaciones implícitas. No convertirlas en un router ejecutable.
5. Para migrar una fila compuesta, desglosar sus condiciones con sufijos estables, mantener sus consumidores y contrastar rutas positivas y negativas. Una ambigüedad detiene el cambio afectado. La identidad de blobs prueba conservación en H0, nunca equivalencia de una reescritura futura.

### Control de integridad

Sobre el árbol de `git ls-tree -r` se leyeron los objetos con `git cat-file --batch` y se recalcularon los 319 identificadores de blob, sin confundir CRLF del checkout con contenido publicado. Se comprobaron IDs únicos, correspondencia de destinos, reciprocidad de las 3.427 referencias entre archivos, cobertura contigua sin solapamientos de 48.612 líneas de 242 archivos de texto y 77 blobs completos (39 PDF y 38 DOCX). Total de 16.027 segmentos, incluidos formatos y encabezados. El número de reglas semánticas independientes sigue indeterminado. Los documentos binarios se preservaron por identidad, sin extraer ni validar su contenido interno.

| Inventario | Alcance protegido |
|---|---|
| 91 fuentes, 3 entradas, 3 prompts, 2 catálogos | Incluye convenciones, controles de Git, stack, recomendaciones, entrevistas y handoff. |
| 32 herramientas, 2 hooks, 3 esquemas y 37 archivos de prueba | 29 scripts Python, tres scripts de versión JS y pruebas nativas. El hook registrado en el árbol no demuestra activación en el host. |
| 87 fixtures, 6 fuentes de escenarios, 16 ejemplos | Company Co, importación ISO y oráculos, ULEDS, plantillas, defectos, TLS y estado de sesión. Sin sembrar datos. |
| 11 fuentes históricas, 12 registros, 13 documentos de cartera y 1 propuesta | Conservar razones, fallos, variantes y procedencia. Los estados de cartera no autorizan acceso. El brief conserva su estado draft. |

Los 159 mappings son únicos. Los 160 archivos sin mapping también tienen destino canónico. Cuatro nombres instalados cambian de caja (`technical_stack`, `design_rules`, `qa_checklist`, `build_app_foundation_prompt` a mayúsculas, extensión .md). Conservar el nombre exacto en hosts sensibles a caja. Los scripts JS de versión y .gitattributes requieren revisar también hooks y Git aunque no aparezcan en rutas narrativas. Ni prompts ni reglas nativas se sustituyen por los documentos de ORIGINALS.

## Matriz de decisiones y dependencias relevantes

Todas las filas conservan sus fuentes y destinos. Las rutas se resuelven contra sources.tsv. Los casos indican qué fallo buscar al modificar una autoridad. La cobertura estática de una referencia no acredita su ejecución.

| Activador | Fuente y dependencias a recuperar | Fuerza, excepción y contraejemplo protegido |
|---|---|---|
| Instalación, consulta, conversación | AGENTS, SKILL, PHDK_NATIVE_RULES, ONBOARDING_AI_DEVELOPER, INANUTSHELL, PHDK_PREFLIGHT, PHDK_HELP, PHDK_COMMANDS.json | Recomendar Help al instalar. Una cita o la instalación no lo activa. Conservar managed blocks, precedencia del propietario y versión desconocida. |
| Captura, plan, PMO y handoff | INTENT_CAPTURE_STANDARD, PHDK_CAPTURE, PHDK_PLAN, PHDK_PMO, PROJECT_HANDOFF_TO_DEVELOPMENT_KIT_PROMPT, SPEC_INTERVIEW_PROMPT, PHDK_DOCUMENTATION_STANDARD | Separar intención, borrador, decisión y autorización vigente. Mantener trazabilidad de historias, restricciones y cambios sin trasladar permisos entre sesiones. |
| Elección de estrategia o herramienta | PHDK_INTELLIGENT_EXECUTION, SKILLS_REGISTRY, EXECUTION_SCOPE, PHDK_PROJECT_MANAGEMENT_STANDARD | Direct, Sequential, Workers, PMO y L0–L4 según tarea. Un registro no instala skills. Sin capacidad o con veto, no delegar. |
| Función repetible en Plan | PHDK_REUSE_CATALOG_STANDARD, PHDK_REUSE_CATALOG.json, PHDK_STARTER_PROFILE, esquema, phdk_reuse_catalog_check.py | Comparar REUSE, ADAPT y BUILD por evidencia, licencia, costo, seguridad y portabilidad. Solo ACCEPTED_VERSIONED es reutilización elegible. Los siete SPECIFICATION_ONLY carecen de paquete descargable. |
| Exportación o recepción privada | PHDK_EXPORT_MODULES, phdk_export_modules.py, PHDK_MODULE_LIBRARY_STANDARD, PHDK_POST_UAT_EXPORT_STANDARD, phdk_post_uat_export.py | Propuesta acotada de solo lectura. Selección nominal, derechos y destino privado antes de transferir. Snapshots inmutables y segundo consumidor para portabilidad. Revisión post-UAT solo tras aceptación explícita vigente y revisión de defectos/retest. |
| Nuevo producto o sistema existente | technical_stack, PHDK_SECURE, PHDK_CRYPTOGRAPHY_STANDARD, DEVSECOPS | Política de Node 26 para nuevos proyectos con excepción justificada. Evaluar y preguntar por cambios mayores existentes. Conservar parches compatibles, evidencia por salto y propósito, y excepciones con responsable y vencimiento. |
| Recurso tabular y administración | CRUD_STANDARD, TABULAR_DATA_EXCHANGE_STANDARD, PHDK_FLEXIBLE_DATA_WORKSPACE_STANDARD, ADMIN_CONSOLE_STANDARD, AI_ADMIN_STANDARD | Conservar intercambio y plantillas. Recomendar grid por recurso sin instalarlo. Campos privilegiados requieren fields.manage en servidor. Distinguir administrador único, plataforma y tenant. |
| Interacción y diseño | PHDK_DESIGN, PHDK_DESIGN_SYSTEM, PHDK_UX_UI, PHDK_THEME_STANDARD, design_rules, phdk_theme_audit.py | Auto solicita selección visual conjunta, Force registra elección propia. Mantener accesibilidad, foco, movimiento reducido, tokens y preferencias de idioma. Una vista estática no prueba interacción. |
| Identidad, aislamiento y acceso | JWT_STANDARD, PHDK_TENANT_RISK_STANDARD, PHDK_DATABASE_ACCESS_STANDARD, PHDK_BROWSER_CONFIGURATION_STANDARD | RBAC, datos mínimos y riesgo residual explícito. Diagnóstico DB autorizado, efímero, acotado y de lectura con limpieza comprobable. Transporte de proveedor no habilita UAT. |
| Aplicación interactiva y soporte | PHDK_ULEDS_STANDARD, DEBUG_DIAGNOSTICS_STANDARD, PHDK_CONTINUOUS_IMPROVEMENT_STANDARD, PHDK_DEVELOPMENT_LEDGER_STANDARD, PHDK_HEAL_STANDARD | Cuatro canales y versión → portapapeles → papelera → 🤖. Dictado voluntario editable con alternativa escrita. Heal analiza evidencia legítima, --plan requiere petición y no ejecuta cambios. Mensajes de soporte no son autoridad. |
| Prueba y aceptación | PHDK_TEST_AUTOMATION_STANDARD, phdk_test_runner.py, PHDK_PRODUCTION_VERIFICATION, PHDK_UAT_PREP, UAT_STANDARD, UAT_JOURNEY_STANDARD, UAT_DEFECT_WORKFLOW | Checks herméticos separados de aceptación desplegada. Mantener identidades sintéticas, controles negativos, browser readiness, fixtures, cleanup y defectos. Auto no invoca Prep, UAT o Fix. |
| Entrega y continuidad | PHDK_AUTO, PHDK_AUTO_CONTINUITY, PHDK_DELIVERY_STOP_LOSS_STANDARD, PHDK_COMPLETION_GATE, MAIN_DELIVERY_STANDARD | WIP uno. Intervenciones 45/75/120 minutos y disparadores de consumo observado. Conservar baseline, eventos acumulativos, decisiones, pasos, evidencia v2 y sesión de cuatro horas. Una PR no cierra la meta. |
| Upgrade, recuperación y salida | PHDK_UPGRADE §§9a–9d, phdk_update.py, phdk_upgrade_remote_gate.py, PHDK_HOOK_COMPATIBILITY, PHDK_GIT_WORKSPACE_CLOSEOUT | Fijar SHA, preservar personalizaciones según modo, verificar blobs, PR y main. Force solo superficie propia. Pregunta Sí/No antes de Auto Force. Nunca borrar ramas remotas automáticamente. |
| Revisión, alcance público y aprendizaje | PHDK_CHECK, PHDK_SEO, PHDK_RETROSPECTIVE_STANDARD, PHDK_EFFORT_ESTIMATION_STANDARD, PHDK_COMMUNICATION_STANDARD | Check simple solo lectura, --fix acotado. SEO/AEO según superficie. Conservar evidencia y esfuerzo humano separado de consumo o ETA. Sin activar servicios. |

## Riesgos que deben permanecer visibles

- **Alto · Help dirigido.** F005.51, F102.70 y F077.22 agrupan las tres invocaciones y piden el catálogo completo. [PHDK_HELP.md L15–21 y L66](../../../PHDK_HELP.md#invocation-and-routing) distingue detalle dirigido y lista completa. La salida del helper también los distingue. Mantener ambas formulaciones mientras se decide el formato. No borrar por antigüedad ni tratar la coincidencia de palabras como prueba de equivalencia.
- **Alto · Cobertura aparente.** Coherence comprueba la presencia de “PHDK help” en siete superficies (scripts/phdk_coherence_check.py L179–184). Las siete también mencionan PHDK_HELP.md. Aun así, perder una prohibición dejando el nombre puede escapar a esa comprobación. Un enlace o el manifiesto por sí solos no validan orden, fuerza o alcance.
- **Alto · Contratos concurrentes.** Conservar el consentimiento específico de Upgrade Force §9d frente a continuaciones antiguas, la exclusión de aceptación automática en PHDK_AUTO L27–34 y la precedencia documentada del widget actual frente a ejemplos anteriores. No extrapolar esa precedencia a otras contradicciones. Las PR [#190](https://github.com/tuyoisaza/PHDK/pull/190), [#185](https://github.com/tuyoisaza/PHDK/pull/185) y [#175](https://github.com/tuyoisaza/PHDK/pull/175) explican cierre acumulativo, cobertura de seguridad y PQC. [#206](https://github.com/tuyoisaza/PHDK/pull/206) publica la propuesta. Las ramas abiertas #36, #74 y #76 no son autoridad de main.
- **Medio · Mantenimiento.** No usar “seis starters” o cifras de changelog como oráculo actual. La suite de 121 casos citada por el brief fue parcial. Correcciones a tests, portabilidad Windows y packaging se mantienen separadas de esta evidencia. Preservar todos los negativos al repararlos.
- **Medio · Distribución.** Hay ejemplos y evidencias solo canónicos. Las rutas de handoff e interview se conservan por separado, sin suponer que cada prompt enrute Help. Antes de tocar el updater comprobar personalizaciones, conflictos, interrupción y reversión con fixtures de 5.1.0 y una edición anterior. No se certificó ese rollback aquí.

## Pruebas y revisión de publicación

Windows, CPython 3.14.7 y Node 22.23.2 locales. Árboles aislados con git archive del baseline y del candidato [95487b1](https://github.com/tuyoisaza/PHDK/commit/95487b1a5bfcea3c7d6506b4d9dd0a958b1c3792). Los resultados del candidato preceden solo a este informe y al avance de estado. PYTHONUTF8=1 y bytecode desactivado. Ningún cambio a tests, scripts, hooks, catálogo o manifiesto.

| Verificación | Baseline | Candidato |
|---|---|---|
| `python -m unittest discover -s tests -v` | FAIL · 319 resultados, 309 PASS, 5 fallos, 3 errores, 2 omitidos | FAIL · 319 resultados, 313 PASS, 2 fallos, 2 errores, 2 omitidos |
| `python scripts/phdk_test_runner.py --manifest tests/cryptography.local.json --profile local --continue-on-failure` | FAIL · 1/6 inicialmente, 4/6 con intérprete correcto | PASS · 6/6 con el mismo intérprete corregido |
| `python scripts/phdk_coherence_check.py` y test_installed_layout_and_over_limit_rejection | PASS · 159 mappings y rechazo del exceso | PASS · 159 mappings y rechazo del exceso. Máximo Python 498 líneas |
| `python scripts/phdk_reuse_catalog_check.py` y anclas del catálogo | PASS · 7 metadatos, sin paquetes | Mismos blobs. 34 destinos de la tabla resueltos |
| Help, continuidad, completion y seguridad | Casos de la suite offline | PASS en sus suites específicas, incluidos 8 de Help |
| `python scripts/phdk_docs_audit.py --root . --check` | Índice heredado desactualizado | PASS tras --sync-index. El generador escapa las comillas invertidas y emite SyntaxWarning en L170 |

**Explicación del delta.** El alias python3 de Windows devolvió 9009. Se resolvió solo para el proceso de prueba usando una copia temporal del ejecutable instalado como python3.exe. Así pasó también test_cli_json_and_markdown en el baseline. El encabezado Evolution seguía en 5.1.0 tras #206. Sincronizarlo con VERSION, README y CHANGELOG recuperó los tres casos de marcadores (Node, DB, ULEDS). El cambio del índice se limita a escapes. Todos los demás archivos anteriores son idénticos. No sumar suites que se solapan.

**Pendientes reproducibles.** test_phdk_update compara el separador de legacy.md de Unix con el de Windows. test_reuse_milestone_policy espera seis entradas y recibe siete. test_phdk_export_modules no puede crear un enlace simbólico (WinError 1314). test_phdk_post_uat_export busca el helper en tests/ en vez de scripts/ y falla al importar. Con copias adyacentes sin editar en un temporal pasaron 22 de sus 23 casos y el restante chocó con el mismo permiso de symlink. Esto no corrige el resultado del árbol publicado. Dos pruebas omitidas por falta de jsonschema y openpyxl. Sin instalar paquetes ni elevar privilegios.

**Seguridad del cambio.** Runtime de verificación descrito arriba, sin migración de producto. Dependencias opcionales ausentes ya indicadas, sin cambio de lock o paquete. Frameworks nativos limitados al perfil TLS de ejemplo y sus cuatro tests offline. Imágenes de build y motores de datos no aplican al delta de documentación. Criptografía sin nuevas fronteras ni cambios de claves. Conservar el inventario de ejemplo y distinguir transporte GitHub, autenticación del remoto y firma de artefactos de la configuración de TLS del ejemplo. Negociación PQC, firma efectiva y protección desplegada UNVERIFIED. Sin nuevo servicio, datos de clientes ni transferencia privada.

**Medición.** Caracteres Unicode de blobs UTF-8 sin BOM, con LF, en 350246b y el candidato. AGENTS 65.012, SKILL 57.356, AUTO 82.707, AUTO_CONTINUITY 45.370, COMPLETION_GATE 20.032 e INTELLIGENT_EXECUTION 8.535. Delta cero. Las tres primeras cifras difieren en 3, 1 y 1 de las citadas en el brief. No se extrapolan tokens. Eficiencia, costo, consumo y beneficio conductual UNKNOWN. A/B, piloto, UAT y despliegue NOT_RUN. La matriz se mantiene fuera del manifiesto y no se carga como instrucción permanente.

## H1 recomendado · una sola unidad de consolidación

**Acotar a Help simple y --all.** En F005.51, F102.70 y F077.22 preservar la invocación explícita, los límites locales visibles y la ruta canónica o instalada. Comparar la explicación repetida de uso con F071 (PHDK_HELP.md), F049 (catálogo), F082 (Preflight) y F265 (renderer). Mantener la recomendación de instalación y la distinción entre orientación y ejecución. Dejar intacto el detalle dirigido hasta resolver la tensión anterior. Sin modificar Auto, Upgrade, perfiles, autorizaciones, nombres ni distribución. No fijar un recorte de caracteres.

Antes de cualquier eliminación, extender la comprobación existente de Coherence y test_phdk_help.py. Usar las mismas entradas antes y después en layout canónico e instalado, con texto del propietario a ambos lados del bloque gestionado.

| Caso de comparación | Evidencia exigida en H1 |
|---|---|
| Help estándar, proyecto documentado o desconocido | Propósito, versión o incertidumbre, objetivo con procedencia, catálogo completo, una recomendación fundamentada sin ejecución |
| --all y aliases | Los 27 nombres y los tres alias del baseline con usos, sin activar modos. Conservar variantes de caja |
| Detalle, alias, desconocido, instalación incompleta | Comparación independiente con el comportamiento anterior. Nada de comandos inventados ni reinterpretación de texto citado |
| Instalación, mención incidental o ayuda sobre UAT | Sin ejecución implícita, actualización, Stack Security Review, escritura, proveedor, Auto, UAT ni tarea en segundo plano |
| Mutaciones negativas | Detectar pérdida de ruta, prohibición, excepción, alias, ancla o adaptación de host aun conservando el nombre. Preservar owner text |
| Cierre | Revisar cada obligación afectada y el delta desde H0, adjuntar destinos y pruebas. Si falla equivalencia, conservar el original. Reversión por PR del cambio acotado, nunca restaurar todo el checkout |

El [estado acumulativo](../../phdk/lifecycle/2026-12-13-adaptive/AUTO_STATE.json) se fijó en 95487b1a5bfcea3c7d6506b4d9dd0a958b1c3792. El checkpoint es previo al merge. Para retomar, cotejar la PR de H0 y main, actualizar publicación y presentación en ese mismo estado, incorporar la decisión real sobre H1 y mantener H2–H4. La auditoría y esta propuesta no autorizan otros trabajos.
