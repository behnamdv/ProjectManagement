# ProjectManagement — GitHub-Vorlage für Softwareprojektmanagement und Software Engineering

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

**Starten Sie Ihr nächstes Softwareprojekt mit einem klaren Plan statt verstreuter Notizen und unklaren Zuständigkeiten.** ProjectManagement ist eine wiederverwendbare, technologieunabhängige GitHub-Vorlage für Softwareprojektmanagement, Softwareentwicklung, Projektplanung und -lieferung, Qualitätssicherung, Sicherheitspraktiken, technische Dokumentation und KI-gestützte Entwicklung.

Sie bietet Teams und KI-Coding-Agenten einen gemeinsamen Rahmen, um Aufgaben zu planen, Entscheidungen festzuhalten, Risiken zu steuern und Ergebnisse anhand nachvollziehbarer Nachweise zu überprüfen.

**[Eigenes Repository aus der Vorlage erstellen](https://github.com/behnamdv/ProjectManagement/generate) · [Projektstart](docs/PROJECT_SETUP.md) · [KI-Engineering-Leitfaden](AI_GUIDE.md) · [Engineering-Kontrollen](docs/ENGINEERING_CONTROLS.md)**

## Weitere Sprachen

- [English](README.md) · [فارسی](README.fa.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md)

## Verbindliches KI-Onboarding\n\n**Für den KI-gestützten Workflow ist ein KI-Assistent oder Coding-Agent erforderlich, der Repository-Dateien lesen kann.** Vor der Implementierung muss der Agent AI_GUIDE.md und relevante Dokumentation lesen, das Repository untersuchen und mit dem Projektverantwortlichen Anforderungen und gewünschte Funktionen klären. Anschließend erstellt er die ausgefüllte PROJECT_AI_RULES.md im Stammverzeichnis auf Grundlage der [Vorlage für projektspezifische KI-Regeln](docs/PROJECT_AI_RULES_TEMPLATE.md). Danach sind beide Dateien vor jeder wesentlichen Arbeit verbindlich. Das Repository kann einen externen KI-Dienst technisch nicht zur Verbindung oder Befolgung zwingen; der Agent muss Repository-Anweisungen unterstützen.\n\n## Welches Problem löst die Vorlage?

In Softwareprojekten bleiben Ziele oft in Chats, Entscheidungen werden nicht dokumentiert, Verantwortlichkeiten sind unklar und Tests oder Qualitätsnachweise fehlen. KI-Werkzeuge können außerdem Änderungen vornehmen, ohne den nötigen Projektkontext zu kennen.

Dieses Repository bietet einen strukturierten Ausgangspunkt für klare Antworten:

- Was entwickeln wir, für wen und mit welchem Ziel?
- Wie sind Umfang, Anforderungen und Abnahmekriterien definiert?
- Wer verantwortet Aufgaben und Entscheidungen?
- Warum wurden bestimmte Technologien und Architekturentscheidungen gewählt?
- Welche Tests und Prüfungen belegen, dass eine Änderung funktioniert?
- Wie werden Sicherheit, Datenschutz, Daten und Abhängigkeiten berücksichtigt?
- Welche Regeln und menschlichen Freigaben gelten für KI-Coding-Agenten?
- Was ist geplant, umgesetzt, getestet, verifiziert oder tatsächlich abgenommen?

Das Ziel: **weniger Unsicherheit, bessere Zusammenarbeit, nachvollziehbare Entscheidungen und verlässlichere Projektergebnisse.**

## Was ist enthalten?

| Bereich | Inhalt |
|---|---|
| KI-gestütztes Engineering | [AI_GUIDE.md](AI_GUIDE.md) definiert projektweite Regeln für Engineering, Sicherheit, Tests, Reviews und wahrheitsgemäße Statusberichte. |
| KI-Agenten-Onboarding | [AGENTS.md](AGENTS.md) beschreibt den Einstiegspunkt für Coding-Agenten und verweist auf die maßgeblichen Anweisungen. |
| Projekt-Setup | [PROJECT_SETUP.md](docs/PROJECT_SETUP.md) führt durch die Anpassung einer neuen Projektkopie. |
| Technologieauswahl | [STACK_BOOTSTRAP.md](docs/playbooks/STACK_BOOTSTRAP.md) unterstützt die Auswahl anhand tatsächlicher Anforderungen. |
| Stack-Beispiele | [STACK_PROFILE_CATALOG.md](docs/playbooks/STACK_PROFILE_CATALOG.md) enthält optionale Beispiele für verschiedene Projekttypen. |
| Engineering Governance | [ENGINEERING_CONTROLS.md](docs/ENGINEERING_CONTROLS.md) ist eine Vorlage für Kontrollen, Verantwortliche, Prüfmethoden und Nachweise. |
| Qualität und Assurance | [QUALITY_ASSURANCE.md](docs/QUALITY_ASSURANCE.md), [QUALITY_SCORECARD.md](docs/QUALITY_SCORECARD.md) und [REPOSITORY_ASSURANCE.md](docs/REPOSITORY_ASSURANCE.md) beschreiben Bewertungsmethoden, dokumentierte Ergebnisse und Grenzen der Nachweise. |
| Architekturentscheidungen | [ARCHITECTURE.md](docs/ARCHITECTURE.md) und die [ADR-Vorlage](docs/decisions/ADR_TEMPLATE.md) unterstützen die Dokumentation technischer Entscheidungen. |
| Zusammenarbeit | GitHub-Issue- und Pull-Request-Vorlagen sowie [CONTRIBUTING.md](CONTRIBUTING.md). |
| Sicherheit | [SECURITY.md](SECURITY.md) beschreibt den grundlegenden Prozess zur Meldung von Sicherheitsproblemen. |
| Automatische Dokumentationsprüfung | GitHub Actions führt Dokumentationsvalidierung und Tests des Validators aus. |

## So starten Sie

1. Erstellen Sie mit [Use this template](https://github.com/behnamdv/ProjectManagement/generate) ein eigenes Repository.
2. Klonen Sie Ihr neues Repository und lesen Sie die zentralen Anweisungen.
3. Dokumentieren Sie Zielgruppe, Problem, Ziele, Umfang, Anforderungen, Abnahmekriterien und Risikoprofil.
4. Wählen Sie Technologien anhand Ihrer Anforderungen. Die Vorlage schreibt keine Programmiersprache oder Framework vor.
5. Passen Sie Dokumentation, Verantwortlichkeiten und Kontrollen an Ihr Projekt an.
6. Ergänzen und starten Sie die erforderlichen Tests, Sicherheitsprüfungen und CI/CD-Prozesse.
7. Halten Sie Ergebnisse, Nachweise, offene Punkte und notwendige Freigaben fest.

Beginnen Sie mit der [Projekt-Setup-Checkliste](docs/PROJECT_SETUP.md).

## Für wen ist die Vorlage gedacht?

- Projektmanager und Delivery Manager
- Softwareentwickler, Engineers und technische Leads
- Start-ups, kleine Teams und Engineering-Organisationen
- Teams mit GitHub Issues, Pull Requests und GitHub Actions
- Teams, die KI-Coding-Assistenten oder Coding-Agenten einsetzen
- Alle, die Projektplanung, Dokumentation, Qualität, Sicherheit und Risikomanagement verbessern möchten

## Technologieunabhängig und anpassbar

Dies ist eine **Vorlage mit Arbeitsrichtlinien, keine sofort ausführbare Anwendung**. Sie legt weder Programmiersprache noch Framework, Datenbank, Cloud-Anbieter oder Architektur fest. Wählen Sie nur, was Ihr Projekt benötigt, und prüfen Sie die passenden Kontrollen anhand aktueller Nachweise.

Vorlagen und Checklisten sind kein Beweis dafür, dass Kontrollen umgesetzt, Tests bestanden oder Compliance-Zertifizierungen erlangt wurden. Auch die Aktivierung sämtlicher GitHub-Sicherheitsfunktionen wird nicht vorausgesetzt.

## Repository-Übersicht

- `AI_GUIDE.md` — KI- und Engineering-Regeln
- `AGENTS.md` — Einstieg für Coding-Agenten
- `docs/PROJECT_SETUP.md` — Checkliste für neue Projekte
- `docs/ENGINEERING_CONTROLS.md` — Kontrollen und Nachweise
- `docs/QUALITY_ASSURANCE.md` — Qualitätssicherung
- `docs/QUALITY_SCORECARD.md` — dokumentierte Qualitätsbewertung
- `docs/REPOSITORY_ASSURANCE.md` — Prüfnachweise und Einschränkungen
- `docs/ARCHITECTURE.md` — Architekturdokumentation
- `docs/decisions/ADR_TEMPLATE.md` — Vorlage für Architekturentscheidungen
- `docs/playbooks/` — Leitfäden zur Technologieauswahl
- `.github/` — GitHub-Vorlagen und Workflows
- `scripts/` — Dokumentationsprüfung und Tests

## Suchbegriffe

Softwareprojektmanagement Vorlage, GitHub Projektvorlage, Software Engineering Template, Projektplanung, Software Delivery, Engineering Governance, KI Coding Agent, AI-assisted Software Development, Qualitätssicherung, Softwaretests, sichere Softwareentwicklung, technische Dokumentation, Architekturentscheidungen, Risikomanagement, GitHub Actions, technologieunabhängige Vorlage.

## Mitarbeit und Sicherheit

Lesen Sie vor Beiträgen [CONTRIBUTING.md](CONTRIBUTING.md). Sicherheitsprobleme melden Sie gemäß [SECURITY.md](SECURITY.md); veröffentlichen Sie keine Geheimnisse oder sensiblen Schwachstellendetails in öffentlichen Issues.

---

**Bereit für klarere Projektarbeit?** [Erstellen Sie Ihr Projekt aus dieser Vorlage](https://github.com/behnamdv/ProjectManagement/generate).
