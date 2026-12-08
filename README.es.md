# ProjectManagement — Plantilla de GitHub para gestión de proyectos de software e ingeniería

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

**Empieza tu próximo proyecto de software con un plan claro, no con tareas dispersas y decisiones perdidas.** ProjectManagement es una plantilla reutilizable e independiente de la tecnología para gestión de proyectos de software, ingeniería de software, planificación y entrega, aseguramiento de calidad, prácticas de seguridad, documentación técnica y desarrollo asistido por IA.

Ofrece a los equipos y agentes de programación con IA una forma compartida de planificar el trabajo, registrar decisiones, gestionar riesgos y comprobar los resultados con evidencias.

**[Crear un repositorio desde esta plantilla](https://github.com/behnamdv/ProjectManagement/generate) · [Guía de inicio](docs/PROJECT_SETUP.md) · [Guía de ingeniería de IA](AI_GUIDE.md) · [Controles de ingeniería](docs/ENGINEERING_CONTROLS.md)**

## Otros idiomas

- [English](README.md) · [فارسی](README.fa.md) · [Deutsch](README.de.md) · [简体中文](README.zh-CN.md)

## Incorporación obligatoria de IA\n\n**El flujo de trabajo asistido por IA requiere un asistente o agente de programación capaz de leer los archivos del repositorio.** Antes de implementar, el agente debe leer AI_GUIDE.md y la documentación pertinente, inspeccionar el repositorio y entrevistar al responsable sobre el proyecto y las funciones deseadas. Después debe crear en la raíz un PROJECT_AI_RULES.md completo, basado en la [plantilla de reglas específicas del proyecto](docs/PROJECT_AI_RULES_TEMPLATE.md). A partir de entonces, ambos documentos son obligatorios antes de cualquier trabajo sustancial. El repositorio no puede obligar técnicamente a un servicio externo de IA a conectarse u obedecer; el agente debe admitir instrucciones del repositorio.\n\n## ¿Qué problema resuelve?

En muchos proyectos, los objetivos quedan repartidos entre conversaciones, las decisiones no se documentan, las responsabilidades no están claras y las pruebas o evidencias de calidad son inconsistentes. Las herramientas de IA también pueden modificar un proyecto sin suficiente contexto.

Este repositorio ofrece una base estructurada para responder preguntas importantes:

- ¿Qué estamos construyendo, para quién y con qué objetivo?
- ¿Cuáles son el alcance, los requisitos y los criterios de aceptación?
- ¿Quién es responsable de cada tarea y decisión?
- ¿Por qué se eligieron determinadas tecnologías y arquitectura?
- ¿Qué pruebas y revisiones demuestran que un cambio funciona?
- ¿Cómo se gestionan la seguridad, la privacidad, los datos y las dependencias?
- ¿Qué instrucciones y aprobaciones humanas necesitan los agentes de IA?
- ¿Qué está planificado, implementado, probado, verificado o aceptado?

El objetivo es sencillo: **menos incertidumbre, mejor colaboración, decisiones trazables y entregas más fiables.**

## ¿Qué incluye?

| Área | Contenido |
|---|---|
| Ingeniería asistida por IA | [AI_GUIDE.md](AI_GUIDE.md) define reglas de ingeniería, seguridad, pruebas, revisión y comunicación veraz del estado. |
| Incorporación de agentes de IA | [AGENTS.md](AGENTS.md) indica el punto de entrada para agentes de programación y las instrucciones principales. |
| Configuración del proyecto | [PROJECT_SETUP.md](docs/PROJECT_SETUP.md) guía la creación y adaptación de un nuevo proyecto. |
| Selección tecnológica | [STACK_BOOTSTRAP.md](docs/playbooks/STACK_BOOTSTRAP.md) ayuda a elegir tecnologías según las necesidades reales. |
| Ejemplos de stacks | [STACK_PROFILE_CATALOG.md](docs/playbooks/STACK_PROFILE_CATALOG.md) ofrece ejemplos opcionales para distintos tipos de proyectos. |
| Gobierno de ingeniería | [ENGINEERING_CONTROLS.md](docs/ENGINEERING_CONTROLS.md) es una matriz inicial de controles, responsables, verificaciones y evidencias. |
| Calidad y assurance | [QUALITY_ASSURANCE.md](docs/QUALITY_ASSURANCE.md), [QUALITY_SCORECARD.md](docs/QUALITY_SCORECARD.md) y [REPOSITORY_ASSURANCE.md](docs/REPOSITORY_ASSURANCE.md) describen métodos, resultados registrados y límites de la evaluación. |
| Arquitectura | [ARCHITECTURE.md](docs/ARCHITECTURE.md) y la [plantilla ADR](docs/decisions/ADR_TEMPLATE.md) ayudan a documentar decisiones técnicas. |
| Colaboración | Plantillas de GitHub Issue y Pull Request, junto con [CONTRIBUTING.md](CONTRIBUTING.md). |
| Seguridad | [SECURITY.md](SECURITY.md) explica el proceso básico para comunicar vulnerabilidades. |
| Validación automática | GitHub Actions ejecuta la validación de documentación y las pruebas del validador. |

## Cómo empezar

1. Crea un repositorio propio con [Use this template](https://github.com/behnamdv/ProjectManagement/generate).
2. Clona el nuevo repositorio y lee las instrucciones principales.
3. Define el problema, los usuarios, los objetivos, el alcance, los requisitos, los criterios de aceptación y el perfil de riesgo.
4. Elige la tecnología según las necesidades reales. Esta plantilla no impone un lenguaje ni un framework.
5. Adapta la documentación, las responsabilidades y los controles a tu proyecto.
6. Añade y ejecuta las pruebas, comprobaciones de seguridad y procesos CI/CD que correspondan.
7. Registra los resultados, las evidencias, los asuntos pendientes y las aprobaciones necesarias.

Empieza con la [lista de configuración del proyecto](docs/PROJECT_SETUP.md).

## ¿Para quién es?

- Directores de proyecto y responsables de entrega
- Desarrolladores, ingenieros de software y líderes técnicos
- Startups, equipos pequeños y organizaciones de ingeniería
- Equipos que usan GitHub Issues, Pull Requests y GitHub Actions
- Equipos que adoptan asistentes o agentes de programación con IA
- Personas que quieren mejorar la planificación, documentación, calidad, seguridad y gestión de riesgos

## Independiente de la tecnología y adaptable

Este repositorio es una **plantilla con guías de trabajo, no una aplicación lista para ejecutar**. No impone lenguaje de programación, framework, base de datos, proveedor cloud ni arquitectura. Selecciona solo lo que necesita tu proyecto y verifica los controles aplicables con evidencias reales.

Las plantillas y listas de comprobación no demuestran por sí mismas que un control esté implementado, que una prueba haya pasado o que exista una certificación de cumplimiento. Tampoco se afirma que todas las funciones de seguridad de GitHub estén activadas.

## Mapa del repositorio

- `AI_GUIDE.md` — reglas de ingeniería e IA
- `AGENTS.md` — punto de entrada para agentes de programación
- `docs/PROJECT_SETUP.md` — lista de configuración de proyectos
- `docs/ENGINEERING_CONTROLS.md` — matriz de controles y evidencias
- `docs/QUALITY_ASSURANCE.md` — método de aseguramiento de calidad
- `docs/QUALITY_SCORECARD.md` — evaluación registrada de la plantilla
- `docs/REPOSITORY_ASSURANCE.md` — evidencias y límites de verificación
- `docs/ARCHITECTURE.md` — documentación de arquitectura
- `docs/decisions/ADR_TEMPLATE.md` — plantilla de decisiones de arquitectura
- `docs/playbooks/` — guías para descubrir y elegir tecnologías
- `.github/` — plantillas y workflows de GitHub
- `scripts/` — herramientas y pruebas de validación documental

## Palabras clave

Plantilla de gestión de proyectos de software, plantilla GitHub, ingeniería de software, planificación de proyectos, entrega de software, gobierno de ingeniería, agentes de programación con IA, desarrollo de software asistido por IA, aseguramiento de calidad, pruebas de software, desarrollo seguro, documentación técnica, decisiones de arquitectura, gestión de riesgos, GitHub Actions, plantilla independiente de tecnología.

## Contribuciones y seguridad

Lee [CONTRIBUTING.md](CONTRIBUTING.md) antes de proponer cambios. Para informar de problemas de seguridad, sigue [SECURITY.md](SECURITY.md); no publiques secretos ni detalles sensibles de vulnerabilidades en issues públicos.

---

**¿Listo para trabajar con más claridad?** [Crea tu proyecto a partir de esta plantilla](https://github.com/behnamdv/ProjectManagement/generate).
