"""All site content, side by side in English, Spanish and Italian.

Edit text here and run `python build/build.py` to regenerate the pages.
Rules kept on purpose:
- Renault work is described generically: no internal system or product names,
  no user counts, no absolute business figures.
- No phone number. Private repositories get no code link.
"""


def T(en, es, it):
    return {"en": en, "es": es, "it": it}


SITE_URL = "https://aleex-cs.github.io/"
EMAIL = "alex.cugnod@proton.me"
LINKEDIN = "https://www.linkedin.com/in/alex-cugnod/"
GITHUB = "https://github.com/aleex-cs"
TFG_URL = "https://uvadoc.uva.es/handle/10324/77805"
CV_PDF = {"en": "Alex_Cugnod_CV_EN.pdf", "es": "Alex_Cugnod_CV_ES.pdf", "it": "Alex_Cugnod_CV_IT.pdf"}

# --------------------------------------------------------------------------- UI

UI = {
    "lang_name": T("English", "Español", "Italiano"),
    "title": T(
        "Alex Cugnod Segovia, statistician and data scientist",
        "Alex Cugnod Segovia, estadístico y data scientist",
        "Alex Cugnod Segovia, statistico e data scientist",
    ),
    "description": T(
        "Statistician and data scientist at Renault Group. Data engineering, forecasting, machine learning, LLM tools and full-stack data products.",
        "Estadístico y data scientist en Renault Group. Ingeniería de datos, predicción, machine learning, herramientas con LLM y productos de datos completos.",
        "Statistico e data scientist in Renault Group. Data engineering, previsione, machine learning, strumenti con LLM e prodotti di dati completi.",
    ),
    "skip": T("Skip to content", "Saltar al contenido", "Vai al contenuto"),
    "nav": {
        "work": T("Work", "Trabajo", "Lavoro"),
        "projects": T("Projects", "Proyectos", "Progetti"),
        "how": T("How I work", "Cómo trabajo", "Come lavoro"),
        "background": T("Background", "Formación", "Formazione"),
        "contact": T("Contact", "Contacto", "Contatti"),
    },
    "hero_role": T(
        "Statistician and data scientist",
        "Estadístico y data scientist",
        "Statistico e data scientist",
    ),
    "hero_lead": T(
        "I work at Renault Group, where I build complete data products: from data engineering and models to the application teams use every day. Outside work I keep building: quantitative research, apps in production and the infrastructure that runs them.",
        "Trabajo en Renault Group, donde construyo productos de datos completos: desde la ingeniería de datos y los modelos hasta la aplicación que los equipos usan cada día. En mi tiempo libre sigo creando: investigación cuantitativa, apps en producción y la infraestructura que las sostiene.",
        "Lavoro in Renault Group, dove costruisco prodotti di dati completi: dall'ingegneria dei dati e dai modelli fino all'applicazione che i team usano ogni giorno. Nel tempo libero continuo a sviluppare progetti: ricerca quantitativa, app in produzione e l'infrastruttura che le fa girare.",
    ),
    "hero_place": T("Valladolid, Spain", "Valladolid, España", "Valladolid, Spagna"),
    "cv": T("Download CV", "Descargar CV", "Scarica il CV"),
    "email_me": T("Email me", "Escríbeme", "Scrivimi"),
    "atlas_title": T("Everything I've built, on one axis", "Todo lo que he hecho, en un solo eje", "Tutto ciò che ho costruito, su un solo asse"),
    "atlas_caption": T(
        "Each dot is a project, placed by start date and field; the line shows how long it ran. Hover over a dot to see what it is, or pick a technique to see where I've used it.",
        "Cada punto es un proyecto, colocado por fecha de inicio y ámbito; la línea indica cuánto duró. Pasa el ratón por un punto para ver qué es, o elige una técnica para ver dónde la he usado.",
        "Ogni punto è un progetto, collocato per data di inizio e ambito; la linea indica quanto è durato. Passa il mouse su un punto per vedere cos'è, o scegli una tecnica per vedere dove l'ho usata.",
    ),
    "atlas_all": T("All", "Todo", "Tutto"),
    "atlas_count": T("{n} projects", "{n} proyectos", "{n} progetti"),
    "atlas_now": T("now", "hoy", "oggi"),
    "atlas_break": T("scale changes", "cambia la escala", "cambia la scala"),
    "kind": {
        "work": T("Work", "Trabajo", "Lavoro"),
        "study": T("University", "Universidad", "Università"),
        "personal": T("Personal", "Personal", "Personale"),
    },
    "lanes": {
        "industry": T("Industry", "Industria", "Industria"),
        "research": T("Research", "Investigación", "Ricerca"),
        "finance": T("Finance", "Finanzas", "Finanza"),
        "culture": T("Film, music, games", "Cine, música, juegos", "Cinema, musica, giochi"),
        "tools": T("Tools", "Herramientas", "Strumenti"),
    },
    "months": T(
        ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"],
        ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"],
        ["G", "F", "M", "A", "M", "G", "L", "A", "S", "O", "N", "D"],
    ),
    "numbers_title": T("In numbers", "En cifras", "In cifre"),
    "work_title": T("Work", "Trabajo", "Lavoro"),
    "modules": T("What it covers", "Qué abarca", "Cosa comprende"),
    "pipeline": T("How the data flows", "Cómo fluyen los datos", "Come scorrono i dati"),
    "thesis_link": T("Read the thesis", "Leer el TFG", "Leggi la tesi"),
    "projects_title": T("Personal projects", "Proyectos personales", "Progetti personali"),
    "projects_intro": T(
        "What I build in my own time. Most are complete products: they have users, run in production or are close to it.",
        "Lo que construyo en mi tiempo libre. Casi todos son productos completos: tienen usuarios, están en producción o cerca de estarlo.",
        "Ciò che costruisco nel tempo libero. Quasi tutti sono prodotti completi: hanno utenti, sono in produzione o quasi.",
    ),
    "more_title": T("Smaller projects and analyses", "Proyectos y análisis más pequeños", "Progetti e analisi più piccoli"),
    "live": T("Visit", "Visitar", "Visita"),
    "case": T("Read the case study", "Leer el caso de estudio", "Leggi il caso di studio"),
    "code": T("Code", "Código", "Codice"),
    "private": T("Private code", "Código privado", "Codice privato"),
    "enlarge": T("Open full-size screenshot", "Abrir la captura a tamaño completo", "Apri lo screenshot a dimensione intera"),
    "how_title": T("How I work", "Cómo trabajo", "Come lavoro"),
    "background_title": T("Background", "Formación", "Formazione"),
    "education": T("Education", "Estudios", "Studi"),
    "languages": T("Languages", "Idiomas", "Lingue"),
    "training": T("Courses", "Cursos", "Corsi"),
    "toolbox": T("Toolbox", "Herramientas", "Strumenti"),
    "contact_title": T("Let's talk", "Hablemos", "Parliamone"),
    "contact_text": T(
        "The quickest way to reach me is email. I reply in Spanish, English or Italian.",
        "La forma más rápida de contactarme es por correo. Respondo en español, inglés o italiano.",
        "Il modo più rapido per contattarmi è l'email. Rispondo in spagnolo, inglese o italiano.",
    ),
    "present": T("present", "actualidad", "oggi"),
    "techniques": T("Techniques", "Técnicas", "Tecniche"),
}

# --------------------------------------------------------------- techniques

TECHNIQUES = {
    "data": T("Data engineering", "Ingeniería de datos", "Data engineering"),
    "forecast": T("Forecasting and time series", "Predicción y series temporales", "Previsione e serie temporali"),
    "ml": T("Machine learning", "Machine learning", "Machine learning"),
    "causal": T("Causal inference and testing", "Inferencia causal y contrastes", "Inferenza causale e test"),
    "bayes": T("Bayesian and multilevel models", "Modelos bayesianos y multinivel", "Modelli bayesiani e multilivello"),
    "nlp": T("NLP and LLMs", "NLP y LLM", "NLP e LLM"),
    "opt": T("Optimisation", "Optimización", "Ottimizzazione"),
    "web": T("Full-stack apps", "Aplicaciones full-stack", "Applicazioni full-stack"),
    "infra": T("Linux, Docker and ops", "Linux, Docker y sistemas", "Linux, Docker e operations"),
    "viz": T("Visualisation and 3D", "Visualización y 3D", "Visualizzazione e 3D"),
}

# ------------------------------------------------------------------ numbers
# Each tile: value, label, source, and which micro-chart to draw.

NUMBERS = [
    {
        "chart": "streams", "wide": True,
        "value": T("≈4 M", "≈4 M", "≈4 M"),
        "label": T(
            "person-day records in the people management app, with hundreds of variables brought together from many different sources",
            "registros persona-día en la aplicación de gestión de personas, con cientos de variables integradas desde muchas fuentes distintas",
            "record persona-giorno nell'app di gestione del personale, con centinaia di variabili integrate da molte fonti diverse",
        ),
        "source": "Renault",
    },
    {
        "chart": "waffle", "wide": True, "n": 96, "hit": 89,
        "value": T("93%", "93 %", "93%"),
        "label": T(
            "of the questions where the AI assistant picks the right analysis, on a fixed set of 96 test questions",
            "de las preguntas en las que el asistente de IA elige el análisis adecuado, en una batería cerrada de 96 preguntas de prueba",
            "delle domande in cui l'assistente IA sceglie l'analisi giusta, su una batteria fissa di 96 domande di prova",
        ),
        "source": "Renault",
    },
    {
        "chart": "shrink", "pct": 9,
        "value": T("<10%", "<10 %", "<10%"),
        "label": T(
            "of its original runtime, after I optimised a vehicle documentation tool",
            "de su tiempo de ejecución original, tras optimizar una herramienta de documentación de vehículos",
            "del tempo di esecuzione originale, dopo aver ottimizzato uno strumento di documentazione dei veicoli",
        ),
        "source": "Renault",
    },
    {
        "chart": "ring", "pct": 95,
        "value": T(">95%", ">95 %", ">95%"),
        "label": T(
            "accuracy predicting, a year ahead, whether vole populations will rise or fall; R² = 0.75 in areas the model never saw",
            "de acierto al predecir con un año de antelación si las poblaciones de topillo subirán o bajarán; R² = 0,75 en zonas que el modelo no había visto",
            "di accuratezza nel prevedere con un anno di anticipo se le popolazioni di arvicola cresceranno o caleranno; R² = 0,75 in zone mai viste dal modello",
        ),
        "source": "ITACyL",
    },
    {
        "chart": "funnel",
        "value": T("145 → 12", "145 → 12", "145 → 12"),
        "label": T(
            "candidate variables narrowed down to the 12 predictors of the vole model",
            "variables candidatas reducidas a los 12 predictores del modelo del topillo",
            "variabili candidate ridotte ai 12 predittori del modello dell'arvicola",
        ),
        "source": "ITACyL",
    },
    {
        "chart": "drawdown", "before": 33, "after": 9,
        "value": T("−9%", "−9 %", "−9%"),
        "label": T(
            "worst drawdown in testing, down from −33%, with a trend-based allocation across asset classes that now runs in production",
            "de peor caída en las pruebas, frente al −33 % de partida, con una asignación por tendencia entre clases de activo que ya está en producción",
            "di drawdown peggiore nei test, rispetto al −33% di partenza, con un'allocazione basata sul trend tra classi di attivo ora in produzione",
        ),
        "source": "Atalaya",
    },
]

# --------------------------------------------------------------------- work
# atlas: start/end as "YYYY-MM"; end None = ongoing. lane in UI["lanes"]. size 1-3.

WORK = [
    {
        "id": "renault",
        "org": "Renault Group",
        "role": T("Data Scientist and Software Engineer", "Data Scientist e ingeniero de software", "Data Scientist e ingegnere del software"),
        "place": T("Innovation department, Palencia", "Departamento de Innovación, Palencia", "Dipartimento Innovazione, Palencia"),
        "dates": T("January 2026 – present", "enero de 2026 – actualidad", "gennaio 2026 – oggi"),
        "intro": T(
            "I work with Renault's three plants in Spain. I take my projects from start to finish: data engineering, models, back end, interface, deployment and user support.",
            "Trabajo con las tres fábricas de Renault en España. Llevo mis proyectos de principio a fin: ingeniería de datos, modelos, backend, interfaz, despliegue y soporte a los usuarios.",
            "Lavoro con i tre stabilimenti Renault in Spagna. Seguo i miei progetti dall'inizio alla fine: ingegneria dei dati, modelli, back end, interfaccia, rilascio e supporto agli utenti.",
        ),
        "lead": {
            "id": "r-people",
            "title": T("People management app", "Aplicación de gestión de personas", "App di gestione del personale"),
            "kicker": T("Data engineering, analytics, forecasting and AI", "Ingeniería de datos, análisis, predicción e IA", "Ingegneria dei dati, analisi, previsione e IA"),
            "hover": T(
                "The app unit heads, line managers and HR use to manage workforce data at the three plants. I designed and built all of it.",
                "La aplicación con la que jefes de unidad, mandos y RR. HH. gestionan los datos de personal de las tres fábricas. La he diseñado y construido entera.",
                "L'app con cui capi unità, capi reparto e risorse umane gestiscono i dati del personale dei tre stabilimenti. L'ho progettata e costruita interamente.",
            ),
            "summary": T(
                "The app unit heads, line managers and HR at the three plants use to manage workforce data: absenteeism, contract extensions, multi-skilling, interviews, daily planning and the organisational structure. I designed and built all of it, and I run it in production.",
                "La aplicación con la que jefes de unidad, mandos y RR. HH. de las tres fábricas gestionan los datos de personal: absentismo, prolongaciones, polivalencia, entrevistas, planificación diaria y estructura organizativa. La he diseñado y construido entera, y la mantengo en producción.",
                "L'app con cui capi unità, capi reparto e risorse umane dei tre stabilimenti gestiscono i dati del personale: assenteismo, proroghe dei contratti, polivalenza, colloqui, pianificazione giornaliera e struttura organizzativa. L'ho progettata e costruita interamente, e la gestisco in produzione.",
            ),
            "bullets": [
                T(
                    "<strong>Data engineering and analysis.</strong> I bring together very different sources (HR systems, planning, BI and forms) into close to 4 million person-day records with hundreds of variables, with validation, versioned caches and scheduled jobs.",
                    "<strong>Ingeniería y análisis de datos.</strong> Integro fuentes muy distintas (sistemas de personal, planificación, BI y formularios) en cerca de 4 millones de registros persona-día con cientos de variables, con validación, cachés versionadas y procesos programados.",
                    "<strong>Ingegneria e analisi dei dati.</strong> Integro fonti molto diverse (sistemi del personale, pianificazione, BI e moduli) in quasi 4 milioni di record persona-giorno con centinaia di variabili, con validazione, cache versionate e processi pianificati.",
                ),
                T(
                    "<strong>Analysis from plant to team:</strong> trends, episode length, recurrence (Bradford factor), planned versus actual staffing, daily reports and shop-floor screens.",
                    "<strong>Análisis desde la fábrica hasta cada equipo:</strong> tendencias, duración de los episodios, reincidencia (factor de Bradford), plantilla planificada frente a real, informes diarios y pantallas para planta.",
                    "<strong>Analisi dallo stabilimento al singolo team:</strong> tendenze, durata degli episodi, recidiva (fattore di Bradford), organico pianificato rispetto a quello reale, report giornalieri e schermi per il reparto.",
                ),
                T(
                    "<strong>Forecasting</strong> with Elastic Net, gradient boosting and SARIMAX under walk-forward validation, explained with SHAP: how many people to hire or move to cover each day.",
                    "<strong>Predicción</strong> con Elastic Net, gradient boosting y SARIMAX con validación walk-forward, explicada con SHAP: cuánta gente hay que contratar o mover para cubrir cada día.",
                    "<strong>Previsione</strong> con Elastic Net, gradient boosting e SARIMAX con validazione walk-forward, spiegata con SHAP: quante persone assumere o spostare per coprire ogni giorno.",
                ),
                T(
                    "<strong>A natural-language assistant</strong>: a local LLM plans and writes on top of real calculations, a verifier checks every figure, and each version is tested against a fixed set of 96 questions.",
                    "<strong>Un asistente en lenguaje natural</strong>: un LLM local planifica y redacta sobre cálculos reales, un verificador comprueba cada cifra y cada versión se prueba con una batería de 96 preguntas.",
                    "<strong>Un assistente in linguaggio naturale</strong>: un LLM locale pianifica e scrive sulla base di calcoli reali, un verificatore controlla ogni numero e ogni versione viene testata su una batteria di 96 domande.",
                ),
            ],
            "modules": [
                ("absence", T("Absenteeism", "Absentismo", "Assenteismo"), T("trends, recurrence, forecasts", "tendencias, reincidencia, previsión", "tendenze, recidiva, previsioni")),
                ("contract", T("Contract extensions", "Prolongaciones", "Proroghe"), T("contract ends and renewals", "fin de contrato y renovaciones", "scadenze e rinnovi")),
                ("skills", T("Multi-skilling", "Polivalencia", "Polivalenza"), T("skills with daily history", "competencias con histórico diario", "competenze con storico giornaliero")),
                ("interview", T("Interviews", "Entrevistas", "Colloqui"), T("import, follow-up, LLM analysis", "importación, seguimiento, análisis con LLM", "importazione, follow-up, analisi con LLM")),
                ("plan", T("Daily planning", "Planificación diaria", "Pianificazione giornaliera"), T("preloaded every day", "precargada cada día", "precaricata ogni giorno")),
                ("org", T("Organisation", "Organización", "Organizzazione"), T("move people between units, exclude, change department", "mover personas entre unidades, excluir, cambiar de departamento", "spostare persone tra unità, escludere, cambiare reparto")),
                ("users", T("Users and permissions", "Usuarios y permisos", "Utenti e permessi"), T("roles, approvals, access by plant down to team", "roles, aprobaciones, acceso por fábrica hasta equipo", "ruoli, approvazioni, accesso dallo stabilimento al team")),
                ("api", T("API for other apps", "API para otras apps", "API per altre app"), T("endpoints that serve other tools", "endpoints que sirven a otras herramientas", "endpoint che servono altri strumenti")),
                ("reports", T("Reports and subscriptions", "Informes y suscripciones", "Report e iscrizioni"), T("daily report, scheduled emails", "informe diario, envíos por correo", "report giornaliero, invii via email")),
                ("trace", T("Traceability", "Trazabilidad", "Tracciabilità"), T("where every figure comes from", "de dónde sale cada cifra", "da dove viene ogni numero")),
                ("help", T("Help and guide", "Ayuda y guía", "Aiuto e guida"), T("guided tour, help on every screen", "recorrido guiado, ayuda en cada pantalla", "tour guidato, aiuto in ogni schermata")),
                ("support", T("Support", "Soporte", "Supporto"), T("issues reported and handled in the app", "incidencias registradas y resueltas en la app", "segnalazioni gestite nell'app")),
                ("ai", T("AI assistant", "Asistente de IA", "Assistente IA"), T("questions in plain language", "preguntas en lenguaje natural", "domande in linguaggio naturale")),
            ],
            "pipeline": [
                (T("Sources", "Fuentes", "Fonti"), T("HR systems, planning, BI, forms", "sistemas de personal, planificación, BI, formularios", "sistemi del personale, pianificazione, BI, moduli")),
                (T("Integration", "Integración", "Integrazione"), T("cleaning, validation, Parquet, versioned caches, scheduled jobs", "limpieza, validación, Parquet, cachés versionadas, procesos programados", "pulizia, validazione, Parquet, cache versionate, processi pianificati")),
                (T("≈4 M records", "≈4 M registros", "≈4 M record"), T("person-day, hundreds of variables", "persona-día, cientos de variables", "persona-giorno, centinaia di variabili")),
                (T("Use", "Uso", "Uso"), T("30+ screens, reports, API, assistant, models", "más de 30 pantallas, informes, API, asistente, modelos", "oltre 30 schermate, report, API, assistente, modelli")),
            ],
            "stack": "Python, FastAPI, pandas, Parquet, scikit-learn, XGBoost, LightGBM, SARIMAX, SHAP, local LLMs, Looker, React, Vite, JWT",
            "tags": ["data", "web", "forecast", "ml", "nlp", "viz"],
            "atlas": {"start": "2026-02", "end": None, "lane": "industry", "size": 3},
        },
        "projects": [
            {
                "id": "r-paint",
                "title": T("Paint shop heat recovery: a digital shadow", "Recuperación de calor en Pintura: una sombra digital", "Recupero di calore in verniciatura: un'ombra digitale"),
                "summary": T(
                    "The first stage of a digital twin. It reads plant data every 15 minutes, measures how much heat is recovered from the paint ovens and where the rest goes, and flags anything abnormal. It only reads: it never acts on the plant.",
                    "La primera etapa de un gemelo digital. Lee datos de planta cada 15 minutos, mide cuánto calor se recupera de los hornos de pintura y a dónde va el resto, y avisa de lo que se sale de lo normal. Solo lee: nunca actúa sobre la planta.",
                    "La prima fase di un gemello digitale. Legge i dati di impianto ogni 15 minuti, misura quanto calore si recupera dai forni di verniciatura e dove va il resto, e segnala ciò che esce dalla norma. Legge soltanto: non agisce mai sull'impianto.",
                ),
                "bullets": [
                    T(
                        "Continuous ingestion with automatic gap recovery, immutable raw data, Parquet and DuckDB.",
                        "Ingesta continua con recuperación automática de huecos, dato bruto inmutable, Parquet y DuckDB.",
                        "Ingestione continua con recupero automatico dei dati mancanti, dato grezzo immutabile, Parquet e DuckDB.",
                    ),
                    T(
                        "Quality checks based on the physics of the circuit; expected demand modelled by regression; fouling detected with bootstrap intervals.",
                        "Controles de calidad basados en la física del circuito; demanda esperada modelada por regresión; ensuciamiento detectado con intervalos bootstrap.",
                        "Controlli di qualità basati sulla fisica del circuito; domanda attesa modellata con regressione; incrostazioni rilevate con intervalli bootstrap.",
                    ),
                    T(
                        "Recovery shown as a rate and in euros, split into what's reachable now and what needs investment; every figure traces back to its source.",
                        "La recuperación se muestra como tasa y en euros, separando lo alcanzable ya de lo que necesita inversión; cada cifra se puede seguir hasta su origen.",
                        "Il recupero è mostrato come tasso e in euro, separando ciò che è raggiungibile subito da ciò che richiede investimenti; ogni numero si può seguire fino alla fonte.",
                    ),
                ],
                "tags": ["data", "forecast", "viz", "web"],
                "atlas": {"start": "2026-10", "end": None, "lane": "industry", "size": 2},
            },
            {
                "id": "r-docs",
                "title": T("Vehicle documentation cross-checker", "Cruce de documentación de vehículos", "Incrocio della documentazione dei veicoli"),
                "summary": T(
                    "An internal tool engineers use every day to cross past production with planned builds and anticipate vehicle configurations that have never been made. I inherited it and maintained and extended it until August 2026.",
                    "Una herramienta interna que los ingenieros usan a diario para cruzar lo fabricado con lo planificado y anticipar configuraciones de vehículo que nunca se han fabricado. La heredé y la mantuve y amplié hasta agosto de 2026.",
                    "Uno strumento interno che gli ingegneri usano ogni giorno per incrociare la produzione passata con quella pianificata e anticipare configurazioni di veicolo mai prodotte. L'ho ereditato, mantenuto ed esteso fino ad agosto 2026.",
                ),
                "bullets": [
                    T(
                        "Cut its runtime to under 10% of the original: Parquet instead of CSV, DuckDB for change detection, caching and profiling.",
                        "Reduje su tiempo de ejecución por debajo del 10 % del original: Parquet en vez de CSV, DuckDB para detectar cambios, cachés y perfilado.",
                        "Ho ridotto il tempo di esecuzione sotto il 10% dell'originale: Parquet al posto di CSV, DuckDB per rilevare le modifiche, cache e profiling.",
                    ),
                    T(
                        "New features and better matching algorithms, with Excel reports that compare each new configuration with the most similar ones already built.",
                        "Nuevas funciones y mejores algoritmos de comparación, con informes en Excel que comparan cada configuración nueva con las más parecidas ya fabricadas.",
                        "Nuove funzioni e algoritmi di confronto migliori, con report Excel che confrontano ogni nuova configurazione con le più simili già prodotte.",
                    ),
                ],
                "tags": ["data"],
                "atlas": {"start": "2026-02", "end": "2026-08", "lane": "industry", "size": 2},
            },
            {
                "id": "r-other",
                "title": T("Other projects", "Otros proyectos", "Altri progetti"),
                "summary": None,
                "bullets": [
                    T(
                        "<strong>Quality dossiers.</strong> A PostgreSQL database with business integrity rules, a review of the BI semantic layer, and clustering of free-text failure comments with multilingual embeddings, UMAP and HDBSCAN.",
                        "<strong>Expedientes de calidad.</strong> Una base de datos PostgreSQL con reglas de integridad de negocio, una revisión de la capa semántica de BI y agrupación de comentarios de fallos en texto libre con embeddings multilingües, UMAP y HDBSCAN.",
                        "<strong>Dossier qualità.</strong> Un database PostgreSQL con regole di integrità di business, una revisione del livello semantico di BI e raggruppamento dei commenti di guasto in testo libero con embedding multilingue, UMAP e HDBSCAN.",
                    ),
                    T(
                        "<strong>Body geometry.</strong> A continuous collector for measurements and a 3D viewer behind a read-only API that only exposes allowed columns.",
                        "<strong>Geometría de carrocería.</strong> Un recolector continuo de mediciones y un visor 3D detrás de una API de solo lectura que solo publica las columnas permitidas.",
                        "<strong>Geometria della scocca.</strong> Un raccoglitore continuo delle misure e un visore 3D dietro un'API in sola lettura che espone solo le colonne consentite.",
                    ),
                    T(
                        "<strong>Plant map.</strong> An illustrated, interactive canvas map of the three plants with explorable departments and animated traffic.",
                        "<strong>Mapa de las fábricas.</strong> Un mapa ilustrado e interactivo en canvas de las tres fábricas, con departamentos explorables y tráfico animado.",
                        "<strong>Mappa degli stabilimenti.</strong> Una mappa illustrata e interattiva su canvas dei tre stabilimenti, con reparti esplorabili e traffico animato.",
                    ),
                ],
                "tags": ["nlp", "ml", "data", "viz"],
                "atlas": {"start": "2026-01", "end": None, "lane": "industry", "size": 2},
            },
        ],
    },
    {
        "id": "itacyl",
        "org": "ITACyL",
        "org_long": T(
            "Agricultural Technology Institute of Castilla y León",
            "Instituto Tecnológico Agrario de Castilla y León",
            "Istituto Tecnologico Agrario di Castilla y León",
        ),
        "role": T("Data Scientist", "Data Scientist", "Data Scientist"),
        "place": T("Valladolid", "Valladolid", "Valladolid"),
        "dates": T("April – July 2025", "abril – julio de 2025", "aprile – luglio 2025"),
        "intro": T(
            "I built the institute's first predictive models for common vole outbreaks, a pest that can devastate crops across the region. The goal was a warning one year ahead, enough time to act.",
            "Construí los primeros modelos predictivos del instituto para las plagas de topillo campesino, que pueden arrasar cultivos en toda la región. El objetivo era avisar con un año de antelación, tiempo suficiente para actuar.",
            "Ho costruito i primi modelli predittivi dell'istituto per le pullulazioni di arvicola campestre, che possono devastare le colture in tutta la regione. L'obiettivo era un allarme con un anno di anticipo, abbastanza per intervenire.",
        ),
        "lead": None,
        "projects": [
            {
                "id": "itacyl-vole",
                "title": T("Early warning for vole outbreaks", "Alerta temprana de plagas de topillo", "Allerta precoce per le arvicole"),
                "summary": None,
                "bullets": [
                    T(
                        "<strong>Built the dataset.</strong> 40 monitoring zones over 39 four-month periods (2012–2024), with an abundance index from field transects and its year-on-year growth rate.",
                        "<strong>Construí el conjunto de datos.</strong> 40 zonas de vigilancia durante 39 periodos cuatrimestrales (2012–2024), con un índice de abundancia a partir de transectos de campo y su tasa de crecimiento interanual.",
                        "<strong>Ho costruito il dataset.</strong> 40 zone di monitoraggio per 39 periodi quadrimestrali (2012–2024), con un indice di abbondanza dai transetti sul campo e il suo tasso di crescita annuo.",
                    ),
                    T(
                        "<strong>Studied the dynamics:</strong> hierarchical clustering of zones, periodograms and autocorrelation, which revealed population cycles of roughly 2 to 7 years.",
                        "<strong>Estudié la dinámica:</strong> clustering jerárquico de zonas, periodogramas y autocorrelación, que revelaron ciclos de población de unos 2 a 7 años.",
                        "<strong>Ho studiato la dinamica:</strong> clustering gerarchico delle zone, periodogrammi e autocorrelazione, che hanno rivelato cicli di popolazione di circa 2-7 anni.",
                    ),
                    T(
                        "<strong>Feature engineering, from 145 variables to 12.</strong> I built 145 candidates from many sources (density lags, land cover from Sentinel-2 satellite maps processed in QGIS, irrigation and tillage from the agricultural parcel register, soil maps and seasonal climate) and narrowed them down to the 12 predictors of the final model.",
                        "<strong>Feature engineering, de 145 variables a 12.</strong> Generé 145 candidatas a partir de muchas fuentes (retardos de densidad, cobertura del suelo con mapas de satélite Sentinel-2 procesados en QGIS, regadío y laboreo del SIGPAC, mapas de suelos y clima por estaciones) y las reduje a los 12 predictores del modelo final.",
                        "<strong>Feature engineering, da 145 variabili a 12.</strong> Ho generato 145 candidate da molte fonti (ritardi di densità, copertura del suolo da mappe satellitari Sentinel-2 elaborate in QGIS, irrigazione e lavorazione dal catasto agricolo SIGPAC, mappe dei suoli e clima stagionale) e le ho ridotte ai 12 predittori del modello finale.",
                    ),
                    T(
                        "<strong>Compared a wide range of models</strong> in R and Python on those 12 predictors (GLM, GAM, mixed models, regularisation, random forest, gradient boosting, SVM, neural networks), with multiple imputation and spatial econometrics.",
                        "<strong>Comparé una amplia gama de modelos</strong> en R y Python sobre esos 12 predictores (GLM, GAM, modelos mixtos, regularización, random forest, gradient boosting, SVM, redes neuronales), con imputación múltiple y econometría espacial.",
                        "<strong>Ho confrontato un'ampia gamma di modelli</strong> in R e Python su quei 12 predittori (GLM, GAM, modelli misti, regolarizzazione, random forest, gradient boosting, SVM, reti neurali), con imputazione multipla ed econometria spaziale.",
                    ),
                    T(
                        "<strong>Result:</strong> R² = 0.75 under geographic validation and over 95% accuracy on the direction of the trend, one year ahead. Thesis graded 9.8/10.",
                        "<strong>Resultado:</strong> R² = 0,75 en validación geográfica y más del 95 % de acierto en la dirección de la tendencia, con un año de antelación. TFG calificado con un 9,8/10.",
                        "<strong>Risultato:</strong> R² = 0,75 in validazione geografica e oltre il 95% di accuratezza sulla direzione della tendenza, con un anno di anticipo. Tesi valutata 9,8/10.",
                    ),
                ],
                "facts": [
                    ("40", T("monitoring zones", "zonas de vigilancia", "zone di monitoraggio")),
                    ("13", T("years of data", "años de datos", "anni di dati")),
                    ("145 → 12", T("variables", "variables", "variabili")),
                    (T("0.75", "0,75", "0,75"), T("R², unseen areas", "R², zonas no vistas", "R², zone non viste")),
                ],
                "tags": ["forecast", "ml", "data"],
                "atlas": {"start": "2025-04", "end": "2025-07", "lane": "research", "size": 2},
            }
        ],
    },
]

# ---------------------------------------------------------- personal projects
# shot: screenshot in assets/shots (or "diagram" for a drawn figure). icon: file in
# assets/icons or a built-in glyph name. size: "big" rows, else cards.

FEATURED = [
    {
        "id": "p-atalaya",
        "title": "Atalaya",
        "icon": "glyph:tower",
        "shot": "diagram:atalaya",
        "size": "big",
        "kicker": T("Quantitative investment research platform", "Plataforma de investigación cuantitativa de inversión", "Piattaforma di ricerca quantitativa sugli investimenti"),
        "summary": T(
            "A complete system that ingests SEC filings, prices, macro and short-selling data, turns them into comparable signals and answers three questions: whether to invest, in what and how much. Every record keeps the moment it was published, so no backtest can ever use information from the future.",
            "Un sistema completo que recoge los documentos que las empresas presentan ante la SEC, precios, datos macro y de ventas en corto, los convierte en señales comparables y responde a tres preguntas: si invertir, en qué y cuánto. Cada registro guarda el momento en que se publicó, así que ningún backtest puede usar información del futuro.",
            "Un sistema completo che acquisisce i filing della SEC, prezzi, dati macro e di vendite allo scoperto, li trasforma in segnali confrontabili e risponde a tre domande: se investire, in cosa e quanto. Ogni record conserva il momento in cui è stato pubblicato, così nessun backtest può usare informazioni dal futuro.",
        ),
        "bullets": [
            T(
                "Layered architecture with a contract between modules: ingestion, a point-in-time store, seven signal modules (insider trades, earnings tone with FinBERT in ONNX, fundamentals, macro, filing events, reports, short interest), fusion, and portfolio and risk.",
                "Arquitectura por capas con un contrato entre módulos: ingesta, almacén point-in-time, siete módulos de señal (operaciones de insiders, tono de resultados con FinBERT en ONNX, fundamentales, macro, eventos de la SEC, informes, posiciones cortas), fusión, y cartera y riesgo.",
                "Architettura a livelli con un contratto tra moduli: acquisizione, archivio point-in-time, sette moduli di segnale (operazioni degli insider, tono dei risultati con FinBERT in ONNX, fondamentali, macro, eventi SEC, report, posizioni corte), fusione, e portafoglio e rischio.",
            ),
            T(
                "Research run to a professional standard: about 85 preregistered hypotheses, Newey-West errors, deflated Sharpe ratios, placebo tests and a final holdout used only once.",
                "Investigación con estándar profesional: unas 85 hipótesis pre-registradas, errores Newey-West, Sharpe deflactado, pruebas placebo y una reserva final que se usa una sola vez.",
                "Ricerca con uno standard professionale: circa 85 ipotesi preregistrate, errori Newey-West, Sharpe deflazionato, test placebo e un holdout finale usato una sola volta.",
            ),
            T(
                "In production, a trend-based allocation across asset classes cut the worst drawdown in testing from −33% to −9%.",
                "En producción, una asignación por tendencia entre clases de activo que en las pruebas redujo la peor caída del −33 % al −9 %.",
                "In produzione, un'allocazione basata sul trend tra classi di attivo che nei test ha ridotto il drawdown peggiore dal −33% al −9%.",
            ),
            T(
                "FastAPI, PostgreSQL with Alembic, DuckDB and Parquet, my own job queue, React and TypeScript, nine Docker services and CI against a real database. One key query went from 49 s to 1 s.",
                "FastAPI, PostgreSQL con Alembic, DuckDB y Parquet, una cola de trabajos propia, React y TypeScript, nueve servicios Docker y CI contra una base de datos real. Una consulta clave pasó de 49 s a 1 s.",
                "FastAPI, PostgreSQL con Alembic, DuckDB e Parquet, una coda di job propria, React e TypeScript, nove servizi Docker e CI contro un database reale. Una query chiave è passata da 49 s a 1 s.",
            ),
        ],
        "links": [("case", "atalaya/", "")],
        "private": True,
        "tags": ["data", "causal", "ml", "nlp", "web", "infra"],
        "atlas": {"start": "2026-08", "end": None, "lane": "finance", "size": 3},
    },
    {
        "id": "p-afterglow",
        "title": "Afterglow",
        "icon": "afterglow.svg",
        "shot": "afterglow",
        "size": "big",
        "kicker": T("A social diary for film and TV, on the web and Android", "Diario social de cine y series, en web y Android", "Diario social di film e serie, sul web e su Android"),
        "summary": T(
            "You log every film or series you watch with a rating, a review, how it made you feel and who recommended it. You follow other people, read their reviews and get detailed statistics on your taste. It's live at afterglowfilm.com.",
            "Registras cada película o serie que ves con nota, reseña, cómo te hizo sentir y quién te la recomendó. Sigues a otras personas, lees sus reseñas y tienes estadísticas detalladas de tus gustos. Está en producción en afterglowfilm.com.",
            "Registri ogni film o serie che guardi con voto, recensione, cosa ti ha fatto provare e chi te l'ha consigliato. Segui altre persone, leggi le loro recensioni e hai statistiche dettagliate sui tuoi gusti. È online su afterglowfilm.com.",
        ),
        "hover": T(
            "A social diary for film and TV: log what you watch, discover what to watch next and see your taste in detailed statistics.",
            "Diario social de cine y series: registras lo que ves, descubres qué ver después y conoces tus gustos con estadísticas detalladas.",
            "Diario social di film e serie: registri ciò che guardi, scopri cosa vedere dopo e conosci i tuoi gusti con statistiche dettagliate.",
        ),
        "bullets": [
            T(
                "Full title pages from TMDb: seasons and episodes, where to stream it, recommendations and release countdowns, with episode-by-episode tracking.",
                "Fichas completas con datos de TMDb: temporadas y episodios, dónde verla, recomendaciones y cuenta atrás de estrenos, con seguimiento episodio a episodio.",
                "Schede complete dai dati di TMDb: stagioni ed episodi, dove vederlo, consigli e conto alla rovescia delle uscite, con monitoraggio episodio per episodio.",
            ),
            T(
                "Statistics by year, genre, country, director or actor, your rating against the audience's, a yearly recap and personal awards.",
                "Estadísticas por año, género, país, director o actor, tu nota frente a la del público, resumen anual y premios personales.",
                "Statistiche per anno, genere, paese, regista o attore, il tuo voto rispetto a quello del pubblico, un riepilogo annuale e premi personali.",
            ),
            T(
                "Imports your history from any spreadsheet or from Letterboxd, IMDb, Trakt, Simkl or TV Time: it detects columns, rating scales and dates, and matches every title.",
                "Importa tu historial desde cualquier hoja de cálculo o desde Letterboxd, IMDb, Trakt, Simkl o TV Time: detecta columnas, escalas de nota y fechas, y empareja cada título.",
                "Importa la tua cronologia da qualsiasi foglio di calcolo o da Letterboxd, IMDb, Trakt, Simkl o TV Time: riconosce colonne, scale di voto e date, e abbina ogni titolo.",
            ),
            T(
                "Installable PWA with offline mode and push notifications, an Android app, two languages, moderation, privacy controls and full data export.",
                "PWA instalable con modo sin conexión y notificaciones push, app de Android, dos idiomas, moderación, controles de privacidad y exportación completa de datos.",
                "PWA installabile con modalità offline e notifiche push, app Android, due lingue, moderazione, controlli di privacy ed esportazione completa dei dati.",
            ),
        ],
        "stack": "Python, FastAPI, SQLite, Jinja, Tailwind, Docker, Cloudflare Tunnel",
        "links": [("live", "https://afterglowfilm.com", "afterglowfilm.com")],
        "private": True,
        "tags": ["web", "data", "infra"],
        "atlas": {"start": "2026-07", "end": None, "lane": "culture", "size": 3},
    },
    {
        "id": "p-needle",
        "title": "Needle",
        "icon": "needle.png",
        "shot": "needle",
        "size": "big",
        "kicker": T("Listening statistics, on the web and Android", "Estadísticas de escucha, en web y Android", "Statistiche di ascolto, sul web e su Android"),
        "summary": T(
            "Turns your whole Last.fm history into a full picture of how you listen: what, when and how much, and how your taste changes over the years. It works in the browser and as an Android app that needs no server.",
            "Convierte todo tu historial de Last.fm en un análisis completo de cómo escuchas música: qué, cuándo y cuánto, y cómo cambian tus gustos con los años. Funciona en el navegador y como app de Android que no necesita servidor.",
            "Trasforma tutta la tua cronologia Last.fm in un quadro completo di come ascolti musica: cosa, quando e quanto, e come cambiano i tuoi gusti negli anni. Funziona nel browser e come app Android che non ha bisogno di un server.",
        ),
        "bullets": [
            T(
                "Seven views: home, a summary with streaks and comparison with the previous period, rankings, habits (clock, weekdays, calendar, sessions), a map of genres by decade and over time, your library and your history with milestones and firsts.",
                "Siete vistas: inicio, resumen con rachas y comparación con el periodo anterior, rankings, hábitos (reloj, días, calendario, sesiones), mapa de géneros por décadas y en el tiempo, biblioteca e historial con hitos y primeras veces.",
                "Sette viste: home, riepilogo con i giorni consecutivi di ascolto e il confronto con il periodo precedente, classifiche, abitudini (orologio, giorni, calendario, sessioni), mappa dei generi per decennio e nel tempo, libreria e cronologia con traguardi e prime volte.",
            ),
            T(
                "Filters by period and time of day across the whole app, live search, a shareable poster and 16 languages.",
                "Filtros por periodo y momento del día en toda la app, búsqueda instantánea, póster para compartir y 16 idiomas.",
                "Filtri per periodo e momento della giornata in tutta l'app, ricerca in tempo reale, un poster da condividere e 16 lingue.",
            ),
            T(
                "Fills in missing data by itself: track lengths, album years, artwork and artist aliases.",
                "Completa los datos que faltan por sí sola: duraciones, año del álbum, portadas y alias de artistas.",
                "Completa da sola i dati mancanti: durate, anno dell'album, copertine e alias degli artisti.",
            ),
            T(
                "The Android app carries Python, pandas and the whole back end inside it; I rewrote the parts of FastAPI and pydantic it needs with the standard library so they run on the phone.",
                "La app de Android lleva dentro Python, pandas y todo el backend; reescribí con la librería estándar las partes de FastAPI y pydantic que necesita para que funcionen en el móvil.",
                "L'app Android contiene Python, pandas e tutto il back end; ho riscritto con la libreria standard le parti di FastAPI e pydantic che servono, così funzionano sul telefono.",
            ),
        ],
        "stack": "Python, pandas, FastAPI, Vite, Plotly, Chaquopy, Android",
        "links": [],
        "private": True,
        "tags": ["web", "viz", "data"],
        "atlas": {"start": "2026-02", "end": None, "lane": "culture", "size": 2},
    },
    {
        "id": "p-server",
        "title": "Maestro",
        "icon": "glyph:server",
        "shot": "server",
        "size": "big",
        "kicker": T("Monitoring with robust statistics", "Monitorización con estadística robusta", "Monitoraggio con statistica robusta"),
        "summary": T(
            "A web panel to watch over and run the Linux server where my apps live: live metrics, phone alerts and automatic detection of unusual behaviour.",
            "Un panel web para vigilar y administrar el servidor Linux donde funcionan mis apps: métricas en directo, avisos al móvil y detección automática de comportamientos fuera de lo normal.",
            "Un pannello web per sorvegliare e gestire il server Linux dove girano le mie app: metriche in tempo reale, avvisi sul telefono e rilevamento automatico dei comportamenti insoliti.",
        ),
        "bullets": [
            T(
                "Live metrics read straight from the system and Docker every two seconds: CPU, temperature, memory, disks and SMART health, network, containers, services and who is connected.",
                "Métricas en tiempo real leídas directamente del sistema y de Docker cada dos segundos: CPU, temperatura, memoria, discos y estado SMART, red, contenedores, servicios y quién está conectado.",
                "Metriche in tempo reale lette direttamente dal sistema e da Docker ogni due secondi: CPU, temperatura, memoria, dischi e stato SMART, rete, container, servizi e chi è connesso.",
            ),
            T(
                "<strong>Anomaly detection with robust statistics:</strong> over 70 variables logged continuously, each compared with what's normal for that hour of the week using the median and MAD over eight weeks, with a learning period and double confirmation before any alert.",
                "<strong>Detección de anomalías con estadística robusta:</strong> más de 70 variables registradas de forma continua, cada una comparada con lo habitual para esa hora de la semana con mediana y MAD sobre ocho semanas, con periodo de aprendizaje y doble confirmación antes de avisar.",
                "<strong>Rilevamento di anomalie con statistica robusta:</strong> oltre 70 variabili registrate di continuo, ognuna confrontata con il normale per quell'ora della settimana con mediana e MAD su otto settimane, con un periodo di apprendimento e doppia conferma prima di ogni avviso.",
            ),
            T(
                "Phone alerts when a problem lasts more than two minutes (a full disk, a crashed container, an expiring certificate, temperature, unusual behaviour) and again when it's resolved.",
                "Avisos al móvil cuando un problema dura más de dos minutos (disco lleno, contenedor caído, certificado a punto de caducar, temperatura, comportamiento inusual) y de nuevo cuando se resuelve.",
                "Avvisi sul telefono quando un problema dura più di due minuti (disco pieno, container caduto, certificato in scadenza, temperatura, comportamento insolito) e di nuovo quando si risolve.",
            ),
            T(
                "Containers that start and stop on demand or on a schedule, a safe shutdown, and layered security: unprivileged read-only container, a custom AppArmor profile, rate-limited login.",
                "Contenedores que se encienden y apagan a demanda o por horario, apagado seguro y seguridad por capas: contenedor sin privilegios y de solo lectura, perfil AppArmor propio, login con límite de intentos.",
                "Container che si accendono e si spengono su richiesta o a orario, spegnimento sicuro e sicurezza a strati: container senza privilegi e in sola lettura, profilo AppArmor dedicato, login con limite di tentativi.",
            ),
        ],
        "stack": "Linux, Docker, Node, Fastify, WebSocket, React, SQLite",
        "links": [],
        "private": True,
        "tags": ["infra", "web", "data"],
        "atlas": {"start": "2026-10", "end": None, "lane": "tools", "size": 3},
    },    {
        "id": "p-game",
        "title": T("Turn-based strategy game", "Juego de estrategia por turnos", "Gioco di strategia a turni"),
        "icon": "glyph:dice",
        "shot": "game",
        "size": "card",
        "kicker": T("An original digital board game", "Un juego de mesa digital original", "Un gioco da tavolo digitale originale"),
        "summary": T(
            "A turn-based economic strategy game on a real city modelled in 3D. Each turn is a quarter: you buy property and businesses, invest in the market, negotiate with other players and adapt to a city government that changes the rules.",
            "Un juego de estrategia económica por turnos sobre una ciudad real modelada en 3D. Cada turno es un trimestre: compras inmuebles y negocios, inviertes en bolsa, negocias con otros jugadores y te adaptas a un gobierno municipal que cambia las reglas.",
            "Un gioco di strategia economica a turni su una città reale modellata in 3D. Ogni turno è un trimestre: compri immobili e attività, investi in borsa, tratti con gli altri giocatori e ti adatti a un governo cittadino che cambia le regole.",
        ),
        "hover": T(
            "An economic strategy game in 3D on a real city: businesses, markets and city politics, against bots with their own personality.",
            "Juego de estrategia económica en 3D sobre una ciudad real: negocios, bolsa y política municipal, contra bots con personalidad propia.",
            "Gioco di strategia economica in 3D su una città reale: attività, borsa e politica cittadina, contro bot con una propria personalità.",
        ),
        "bullets": [
            T(
                "<strong>Economy:</strong> businesses with revenue and costs, a market with shares, bonds, crypto and options that moves between turns, debt with interest and taxes.",
                "<strong>Economía:</strong> negocios con ingresos y costes, un mercado con acciones, bonos, criptomonedas y opciones que se mueve entre turnos, deuda con intereses e impuestos.",
                "<strong>Economia:</strong> attività con ricavi e costi, un mercato con azioni, obbligazioni, cripto e opzioni che si muove tra un turno e l'altro, debito con interessi e tasse.",
            ),
            T(
                "<strong>Politics and negotiation:</strong> elections every four years under different electoral systems, mayors whose measures change the rules, contracts between players and more than 40 events reported in a quarterly newspaper.",
                "<strong>Política y negociación:</strong> elecciones cada cuatro años con distintos sistemas electorales, alcaldes cuyas medidas cambian las reglas, contratos entre jugadores y más de 40 sucesos que cuenta un periódico trimestral.",
                "<strong>Politica e negoziazione:</strong> elezioni ogni quattro anni con sistemi elettorali diversi, sindaci le cui misure cambiano le regole, contratti tra giocatori e oltre 40 eventi raccontati da un giornale trimestrale.",
            ),
            T(
                "<strong>Under the hood:</strong> bots that play on imperfect information, a simulator that plays whole games to balance them, and a deterministic core with seeded randomness, reproducible games and versioned saves.",
                "<strong>Por dentro:</strong> bots que juegan con información imperfecta, un simulador que juega partidas enteras para equilibrarlas y un núcleo determinista con azar con semilla, partidas reproducibles y guardados versionados.",
                "<strong>Sotto il cofano:</strong> bot che giocano con informazione imperfetta, un simulatore che gioca partite intere per bilanciarle e un nucleo deterministico con casualità con seme, partite riproducibili e salvataggi versionati.",
            ),
        ],
        "stack": "TypeScript, React, three.js, OpenStreetMap",
        "links": [],
        "private": True,
        "tags": ["viz", "web", "opt"],
        "atlas": {"start": "2026-10", "end": None, "lane": "culture", "size": 2},
    },
    {
        "id": "p-revelado",
        "title": "Revelado",
        "icon": "revelado.svg",
        "shot": "revelado",
        "size": "card",
        "kicker": T("Analysis of a film collection", "Análisis de una colección de cine", "Analisi di una collezione di film"),
        "summary": T(
            "Everything that can be learned from a film archive (mine has almost a thousand titles): directors, genres, countries and decades, trends over time, awards, biases, a world atlas, recommendations and an assistant that answers questions about the collection.",
            "Todo lo que se puede sacar de un archivo de películas (el mío tiene casi mil): directores, géneros, países y décadas, evolución en el tiempo, premios, sesgos, un atlas mundial, recomendaciones y un asistente que responde preguntas sobre la colección.",
            "Tutto ciò che si può ricavare da un archivio di film (il mio ne ha quasi mille): registi, generi, paesi e decenni, evoluzione nel tempo, premi, bias, un atlante mondiale, consigli e un assistente che risponde a domande sulla collezione.",
        ),
        "bullets": [
            T(
                "The mood of each film with a local LLM, plus TF-IDF and clustering to group films by tone and theme.",
                "El tono de cada película con un LLM local, y TF-IDF y clustering para agruparlas por tono y temas.",
                "Il tono di ogni film con un LLM locale, più TF-IDF e clustering per raggrupparli per tono e temi.",
            ),
            T(
                "An LLM agent with its own tools over the data, with interchangeable local and cloud providers.",
                "Un agente LLM con herramientas propias sobre los datos, con proveedores locales o en la nube intercambiables.",
                "Un agente LLM con strumenti propri sui dati, con fornitori locali o cloud intercambiabili.",
            ),
            T(
                "It grew out of years of analysis in R (regression, ANOVA, PCA) and is now a FastAPI and Vite app.",
                "Nació de años de análisis en R (regresión, ANOVA, ACP) y hoy es una app en FastAPI y Vite.",
                "È nata da anni di analisi in R (regressione, ANOVA, PCA) e oggi è un'app in FastAPI e Vite.",
            ),
        ],
        "links": [],
        "private": True,
        "tags": ["ml", "nlp", "viz", "web"],
        "atlas": {"start": "2026-04", "end": None, "lane": "culture", "size": 2},
    },
    {
        "id": "p-trips",
        "title": T("Trip planner", "Planificador de viajes", "Pianificatore di viaggi"),
        "icon": "trips.svg",
        "shot": "trips",
        "size": "card",
        "kicker": T("Operations research for travelling", "Investigación operativa para viajar", "Ricerca operativa per viaggiare"),
        "summary": T(
            "Plans a whole trip, what to see, where to eat and sleep, how to get around and what it costs, and writes a minute-by-minute itinerary on a 3D map.",
            "Planifica un viaje entero, qué ver, dónde comer y dormir, cómo moverse y cuánto cuesta, y genera un itinerario minuto a minuto sobre un mapa 3D.",
            "Pianifica un viaggio intero, cosa vedere, dove mangiare e dormire, come spostarsi e quanto costa, e genera un itinerario minuto per minuto su una mappa 3D.",
        ),
        "bullets": [
            T(
                "The itinerary is a Team Orienteering Problem with Time Windows, solved with an insertion heuristic and 2-opt: opening hours, pace, meals, budget and fixed visits.",
                "El itinerario es un Team Orienteering Problem with Time Windows, resuelto con una heurística de inserción y 2-opt: horarios, ritmo, comidas, presupuesto y visitas fijadas.",
                "L'itinerario è un Team Orienteering Problem with Time Windows, risolto con un'euristica di inserimento e 2-opt: orari, ritmo, pasti, budget e visite fissate.",
            ),
            T(
                "Accounts for the forecast or usual weather, daylight and how safe each area is by day and night; shared expenses and export to Word, PDF and calendar.",
                "Tiene en cuenta el tiempo previsto o el clima habitual, las horas de luz y la seguridad de cada zona de día y de noche; gastos compartidos y exportación a Word, PDF y calendario.",
                "Tiene conto del meteo previsto o del clima abituale, delle ore di luce e della sicurezza di ogni zona di giorno e di notte; spese condivise ed esportazione in Word, PDF e calendario.",
            ),
        ],
        "stack": "TypeScript, Fastify, React, MapLibre, Wikidata, OSRM, Claude API",
        "links": [],
        "private": True,
        "tags": ["opt", "web", "viz", "nlp"],
        "atlas": {"start": "2026-11", "end": None, "lane": "tools", "size": 2},
    },
    {
        "id": "p-games",
        "title": T("Video game catalogue", "Catálogo de videojuegos", "Catalogo di videogiochi"),
        "icon": "glyph:gamepad",
        "shot": "games",
        "size": "card",
        "kicker": T("Recommenders borrowed from other fields", "Recomendadores sacados de otras disciplinas", "Sistemi di raccomandazione presi da altre discipline"),
        "summary": T(
            "A video game diary on top of a local database that fills itself from seven sources (IGDB, RAWG, Steam, OpenCritic, CheapShark, Wikidata and Wikipedia): credits, series, reviews, length, prices and awards.",
            "Un diario de videojuegos sobre una base de datos local que se completa sola desde siete fuentes (IGDB, RAWG, Steam, OpenCritic, CheapShark, Wikidata y Wikipedia): créditos, sagas, crítica, duración, precios y premios.",
            "Un diario di videogiochi su un database locale che si completa da solo da sette fonti (IGDB, RAWG, Steam, OpenCritic, CheapShark, Wikidata e Wikipedia): crediti, saghe, critica, durata, prezzi e premi.",
        ),
        "bullets": [
            T(
                "<strong>Elo duels</strong> rank the library, choosing the duels that add the most information.",
                "<strong>Duelos Elo</strong> para ordenar la biblioteca, eligiendo los duelos que más información aportan.",
                "<strong>Duelli Elo</strong> per ordinare la libreria, scegliendo i duelli che aggiungono più informazione.",
            ),
            T(
                "<strong>A Markowitz-style portfolio</strong> of picks: the expected rating comes from neighbours weighted by affinity and the risk from their spread, with an efficient frontier and a Herfindahl index of how concentrated the library is.",
                "<strong>Una cartera estilo Markowitz</strong>: la nota esperada sale de vecinos ponderados por afinidad y el riesgo de su dispersión, con frontera eficiente e índice de Herfindahl de lo concentrada que está la biblioteca.",
                "<strong>Un portafoglio alla Markowitz</strong>: il voto atteso viene da vicini ponderati per affinità e il rischio dalla loro dispersione, con frontiera efficiente e indice di Herfindahl della concentrazione della libreria.",
            ),
            T(
                "<strong>A genetic lab</strong> that crosses two games with Mendelian inheritance and matches the result to real games by cosine similarity.",
                "<strong>Un laboratorio genético</strong> que cruza dos juegos con herencia mendeliana y compara el resultado con juegos reales por similitud coseno.",
                "<strong>Un laboratorio genetico</strong> che incrocia due giochi con ereditarietà mendeliana e confronta il risultato con giochi reali per similarità del coseno.",
            ),
        ],
        "stack": "Python, SQLite (FTS5), Pillow, HTML, CSS, JavaScript",
        "links": [],
        "private": True,
        "tags": ["ml", "opt", "data"],
        "atlas": {"start": "2026-11", "end": None, "lane": "culture", "size": 1},
    },
    {
        "id": "p-family",
        "title": "Famiglia",
        "icon": "glyph:tree",
        "shot": "family",
        "size": "card",
        "kicker": T("Genealogy with maps and migrations", "Genealogía con mapas y migraciones", "Genealogia con mappe e migrazioni"),
        "summary": T(
            "A family history app: people, relationships, life events, houses, photos and documents, with a map of where everyone lived.",
            "Una app de historia familiar: personas, parentescos, eventos, casas, fotos y documentos, con un mapa de dónde vivió cada uno.",
            "Un'app di storia familiare: persone, parentele, eventi, case, foto e documenti, con una mappa di dove ha vissuto ognuno.",
        ),
        "bullets": [
            T(
                "Automatic findings: inconsistent relationships, migrations with distance and bearing, and names that echo from grandparents to grandchildren.",
                "Hallazgos automáticos: parentescos incoherentes, migraciones con distancia y rumbo, y nombres que se repiten de abuelos a nietos.",
                "Scoperte automatiche: parentele incoerenti, migrazioni con distanza e direzione, e nomi che si ripetono dai nonni ai nipoti.",
            ),
            T(
                "A seeded generator of test families, so it can be developed and shown without real data.",
                "Un generador de familias de prueba con semilla, para desarrollarla y enseñarla sin datos reales.",
                "Un generatore di famiglie di prova con seme, per svilupparla e mostrarla senza dati reali.",
            ),
        ],
        "stack": "TypeScript, React, Leaflet, Node, Fastify, PostgreSQL",
        "links": [],
        "private": True,
        "tags": ["web", "data"],
        "atlas": {"start": "2026-09", "end": "2026-09", "lane": "tools", "size": 1},
    }
]

MORE = [
    {
        "id": "p-worldcup",
        "title": T("World Cup 2026 prediction model", "Modelo de predicción del Mundial 2026", "Modello di previsione dei Mondiali 2026"),
        "text": T(
            "Elo ratings with XGBoost and LightGBM, calibrated probabilities, Brier score, travel and climate variables, and a Monte Carlo simulation of the whole tournament. Plus a prediction app, used throughout the tournament, that rewards early calls.",
            "Ratings Elo con XGBoost y LightGBM, probabilidades calibradas, Brier score, variables de viaje y clima, y simulación Monte Carlo del torneo entero. Además, una app de pronósticos que premia acertar pronto, usada durante todo el torneo.",
            "Rating Elo con XGBoost e LightGBM, probabilità calibrate, Brier score, variabili di viaggio e clima, e simulazione Monte Carlo dell'intero torneo. In più, un'app di pronostici che premia chi indovina prima, usata per tutto il torneo.",
        ),
        "link": [
            (T("Model", "Modelo", "Modello"), "https://github.com/aleex-cs/wc2026-model"),
            (T("Prediction app", "App de pronósticos", "App di pronostici"), "https://github.com/aleex-cs/2026wc-pred"),
        ],
        "tags": ["ml", "forecast", "web"],
        "atlas": {"start": "2026-06", "end": "2026-07", "lane": "culture", "size": 2},
    },
    {
        "id": "p-cartera",
        "title": T("Personal finance, fully local", "Finanzas personales en local", "Finanze personali in locale"),
        "text": T(
            "Net worth and portfolio built from official bank and broker statements, with no account connections. Time- and money-weighted returns, Spanish FIFO tax lots and a local LLM that categorises spending.",
            "Patrimonio y cartera a partir de los extractos oficiales del banco y los brókers, sin conectar cuentas. Rentabilidad ponderada por tiempo y por dinero, lotes fiscales FIFO a la española y un LLM local que categoriza los gastos.",
            "Patrimonio e portafoglio dagli estratti ufficiali di banca e broker, senza collegare conti. Rendimenti ponderati per tempo e per denaro, lotti fiscali FIFO secondo le regole spagnole e un LLM locale che classifica le spese.",
        ),
        "link": None,
        "tags": ["data", "web", "nlp"],
        "atlas": {"start": "2026-09", "end": None, "lane": "finance", "size": 2},
    },
    {
        "id": "p-pisa",
        "title": T("PISA Spain: multilevel Bayesian model", "PISA España: modelo bayesiano multinivel", "PISA Spagna: modello bayesiano multilivello"),
        "text": T(
            "A three-level hierarchical model in PyMC (student, school, region) fitted to all ten PISA 2022 plausible values. 20% of the variation in maths lies between schools and regions, and social composition explains 60% of the differences between schools.",
            "Modelo jerárquico de tres niveles en PyMC (alumno, centro y comunidad) con los diez valores plausibles de PISA 2022. El 20 % de la variación en matemáticas está entre centros y comunidades, y la composición social explica el 60 % de las diferencias entre centros.",
            "Modello gerarchico a tre livelli in PyMC (studente, scuola, comunità autonoma) sui dieci plausible values di PISA 2022. Il 20% della variazione in matematica sta tra scuole e comunità, e la composizione sociale spiega il 60% delle differenze tra scuole.",
        ),
        "link": "https://github.com/aleex-cs/estudios-datos-publicos",
        "tags": ["bayes"],
        "atlas": {"start": "2026-10", "end": "2026-11", "lane": "research", "size": 1},
    },
    {
        "id": "p-smi",
        "title": T("Minimum wage and employment", "Salario mínimo y empleo", "Salario minimo e occupazione"),
        "text": T(
            "A dose-response difference-in-differences on the 22% rise of 2019, across Spain's 17 regions with INE data. The event study uncovers earlier convergence that would bias the estimate; measured against that trend, no job losses are detected (wild cluster bootstrap and permutation tests).",
            "Diferencias en diferencias por intensidad sobre la subida del 22 % de 2019, con las 17 comunidades y datos del INE. El estudio de eventos destapa una convergencia previa que sesgaría la estimación; frente a esa tendencia no se detecta destrucción de empleo (wild cluster bootstrap y permutaciones).",
            "Difference-in-differences per intensità sull'aumento del 22% del 2019, sulle 17 comunità autonome con dati dell'INE. L'event study rivela una convergenza precedente che falserebbe la stima; rispetto a quel trend non emergono perdite di occupazione (wild cluster bootstrap e test di permutazione).",
        ),
        "link": "https://github.com/aleex-cs/estudios-datos-publicos",
        "tags": ["causal"],
        "atlas": {"start": "2026-09", "end": "2026-11", "lane": "research", "size": 1},
    },
    {
        "id": "p-statguard",
        "title": T("Model audit for the EU AI Act", "Auditoría de modelos para el AI Act", "Audit dei modelli per l'AI Act"),
        "text": T(
            "Checks fairness (disparate impact, equal opportunity), drift (PSI, Kolmogorov-Smirnov, Wasserstein, Jensen-Shannon) and synthetic-data fidelity, with an API, a demo and an explainer article.",
            "Revisa equidad (disparate impact, igualdad de oportunidades), deriva (PSI, Kolmogorov-Smirnov, Wasserstein, Jensen-Shannon) y fidelidad de datos sintéticos, con API, demo y un artículo divulgativo.",
            "Verifica equità (disparate impact, pari opportunità), drift (PSI, Kolmogorov-Smirnov, Wasserstein, Jensen-Shannon) e fedeltà dei dati sintetici, con API, demo e un articolo divulgativo.",
        ),
        "link": None,
        "tags": ["ml", "web"],
        "atlas": {"start": "2026-09", "end": "2026-09", "lane": "research", "size": 1},
    },
    {
        "id": "p-stylo",
        "title": T("Stylometry of literary characters", "Estilometría de personajes literarios", "Stilometria dei personaggi letterari"),
        "text": T(
            "Compares characters across about 275 books: spaCy for named entities, a local LLM to profile each character, multilingual embeddings for similarity.",
            "Compara personajes de unos 275 libros: spaCy para las entidades, un LLM local para describir a cada personaje y embeddings multilingües para medir parecidos.",
            "Confronta personaggi di circa 275 libri: spaCy per le entità, un LLM locale per descrivere ogni personaggio ed embedding multilingue per misurare le somiglianze.",
        ),
        "link": None,
        "tags": ["nlp"],
        "atlas": {"start": "2026-07", "end": "2026-10", "lane": "research", "size": 1},
    },
    {
        "id": "p-markowitz",
        "title": T("Portfolio optimisation", "Optimización de carteras", "Ottimizzazione di portafoglio"),
        "text": T(
            "Efficient frontier with robust covariance estimators in R, later an app with a backtest, VaR and CVaR.",
            "Frontera eficiente con estimadores robustos de covarianza en R y, después, una app con backtest, VaR y CVaR.",
            "Frontiera efficiente con stimatori robusti della covarianza in R e poi un'app con backtest, VaR e CVaR.",
        ),
        "link": "https://github.com/aleex-cs/financial-portfolio-optimization",
        "tags": ["opt"],
        "atlas": {"start": "2025-10", "end": "2025-10", "lane": "finance", "size": 1},
    },
    {
        "id": "p-datapipe",
        "title": "DataPipe",
        "text": T(
            "Upload a code project and get an interactive graph of its data flow, from static analysis of the Python syntax tree, drawn with D3.",
            "Sube un proyecto de código y obtén un grafo interactivo de su flujo de datos, a partir del análisis estático del árbol sintáctico de Python, dibujado con D3.",
            "Carica un progetto di codice e ottieni un grafo interattivo del suo flusso di dati, dall'analisi statica dell'albero sintattico di Python, disegnato con D3.",
        ),
        "link": None,
        "tags": ["viz", "web"],
        "atlas": {"start": "2026-09", "end": None, "lane": "tools", "size": 1},
    },
]

# ---------------------------------------------------------------- how I work

HOW = [
    {
        "icon": "rigor",
        "title": T("Statistical rigour", "Rigor estadístico", "Rigore statistico"),
        "text": T(
            "I validate every model under the conditions it will be used in, compare it with simpler alternatives and document its assumptions. A figure only goes into a report when I know exactly where it comes from.",
            "Valido cada modelo en las condiciones en que se va a usar, lo comparo con alternativas más sencillas y documento sus supuestos. Una cifra solo llega a un informe cuando sé exactamente de dónde sale.",
            "Valido ogni modello nelle condizioni in cui verrà usato, lo confronto con alternative più semplici e ne documento le ipotesi. Un numero entra in un report solo quando so esattamente da dove viene.",
        ),
    },
    {
        "icon": "stack",
        "title": T("End to end", "De principio a fin", "Dall'inizio alla fine"),
        "text": T(
            "From raw data to a tool in production: data engineering, models, back end, interface, deployment and support. Fewer hand-offs, and nothing gets lost between steps.",
            "Desde el dato en bruto hasta la herramienta en producción: ingeniería de datos, modelos, backend, interfaz, despliegue y soporte. Menos traspasos, y nada se pierde entre un paso y otro.",
            "Dal dato grezzo allo strumento in produzione: ingegneria dei dati, modelli, back end, interfaccia, rilascio e supporto. Meno passaggi di mano, e nulla si perde tra un passo e l'altro.",
        ),
    },
    {
        "icon": "people",
        "title": T("Built around the decision", "Pensado para quien decide", "Pensato per chi decide"),
        "text": T(
            "Before building, I find out which decision the tool has to support and talk with the people who make it. Then I make the result easy to read and easy to trust.",
            "Antes de construir, entiendo qué decisión tiene que apoyar la herramienta y hablo con quien la toma. Después hago que el resultado se entienda a la primera y que inspire confianza.",
            "Prima di costruire, capisco quale decisione deve supportare lo strumento e parlo con chi la prende. Poi rendo il risultato facile da leggere e affidabile.",
        ),
    },
    {
        "icon": "shield",
        "title": T("Careful with sensitive data", "Cuidado con los datos sensibles", "Attenzione ai dati sensibili"),
        "text": T(
            "Fine-grained permissions, the minimum access needed, and local processing when the data calls for it.",
            "Permisos detallados, el acceso mínimo necesario y procesamiento local cuando los datos lo requieren.",
            "Permessi granulari, l'accesso minimo necessario ed elaborazione locale quando i dati lo richiedono.",
        ),
    },
    {
        "icon": "doc",
        "title": T("Built to last", "Hecho para durar", "Fatto per durare"),
        "text": T(
            "Recorded decisions, tested code and documentation written so that someone else can pick up the work.",
            "Decisiones registradas, código con tests y documentación pensada para que otra persona pueda continuar el trabajo.",
            "Decisioni registrate, codice testato e documentazione scritta perché un'altra persona possa continuare il lavoro.",
        ),
    },
    {
        "icon": "spark",
        "title": T("AI with quality control", "IA con control de calidad", "IA con controllo di qualità"),
        "text": T(
            "I use LLMs and coding assistants as tools, with evaluation suites, automatic checks and clear rules.",
            "Uso LLM y asistentes de código como herramientas, con baterías de evaluación, comprobaciones automáticas y reglas claras.",
            "Uso LLM e assistenti di programmazione come strumenti, con batterie di test, controlli automatici e regole chiare.",
        ),
    },
]

# ---------------------------------------------------------------- background

EDUCATION = {
    "degree": T("BSc in Statistics", "Grado en Estadística", "Laurea in Statistica"),
    "school": T("University of Valladolid", "Universidad de Valladolid", "Università di Valladolid"),
    "dates": "2021 – 2025",
    "thesis": T(
        "Thesis: predictive models of common vole population fluctuations and crop risk, carried out at ITACyL.",
        "TFG: modelos predictivos de las fluctuaciones de población del topillo campesino y del riesgo para los cultivos, realizado en el ITACyL.",
        "Tesi: modelli predittivi delle fluttuazioni di popolazione dell'arvicola campestre e del rischio per le colture, svolta presso l'ITACyL.",
    ),
    "grade": T("Graded 9.8/10", "Calificación: 9,8/10", "Voto: 9,8/10"),
    "atlas": {"start": "2021-09", "end": "2025-07", "lane": "research", "size": 1},
}

LANGUAGES = [
    (T("Spanish", "Español", "Spagnolo"), T("Native", "Nativo", "Madrelingua"), 5),
    (T("English", "Inglés", "Inglese"), T("Professional, used daily", "Profesional, lo uso a diario", "Professionale, lo uso ogni giorno"), 4),
    (T("Italian", "Italiano", "Italiano"), T("Advanced", "Avanzado", "Avanzato"), 4),
]

TRAINING = [
    ("Looker", T("Renault Group, internal training", "Renault Group, formación interna", "Renault Group, formazione interna"), None),
    ("Agentic AI: Building Data-First AI Agents", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/2b9aa83b226385c3b98be14f3d1f709c41ba341da7576b73d2c45252afe4388f"),
    ("Build with AI: Autonomous Agents with LangChain and Hugging Face", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/08f4a6c5994d211d9ed641870e6ef263fa5ce743c299e3a916ccd00ca31f6ab2"),
    ("Building a Personalized Chatbot with OpenAI and LangChain", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/d58803a73453eb3a21fb0d6e04cb1178cfa47a0e417007651b1c65092bd8222a"),
    ("Program Evaluation for Data Science", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/308e4f684573e60adc641f576f9d6640e25de20a0b2cf4c1c25c62671a5c8b8b"),
    ("Advanced NoSQL for Data Science", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/9b2c5bcb25de3952842363b87d5f2b2396f9123955e2969742671da3a38d4220"),
    ("AWS Certified Machine Learning – Specialty, exam prep", "LinkedIn Learning", "https://www.linkedin.com/learning/certificates/c6980b87f040dd6cce36d2004715f9fae47e43a742152da339a9abcda7a7b52f"),
]

TOOLBOX = [
    (T("Statistics and ML", "Estadística y ML", "Statistica e ML"),
     "GLM, GAM, mixed models, quantile regression, Bayesian (PyMC), difference-in-differences, SARIMAX, scikit-learn, XGBoost, LightGBM, SHAP, bootstrap"),
    (T("Languages", "Lenguajes", "Linguaggi"), "Python, R, SQL, TypeScript, JavaScript, Bash, PowerShell"),
    (T("Data", "Datos", "Dati"), "pandas, DuckDB, Parquet, PostgreSQL, SQLite, Looker, QGIS, APIs and open data"),
    (T("NLP and LLMs", "NLP y LLM", "NLP e LLM"), "Transformers, FinBERT, spaCy, sentence-transformers, UMAP, HDBSCAN, local LLMs, Claude and Gemini APIs"),
    (T("Apps", "Aplicaciones", "Applicazioni"), "FastAPI, Fastify, React, Vite, Plotly, D3, three.js, MapLibre, PWA, Android"),
    (T("Ops", "Sistemas", "Operations"), "Linux, Docker Compose, GitHub Actions, systemd, AppArmor, Tailscale, Cloudflare Tunnel"),
]
