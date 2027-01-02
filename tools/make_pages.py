#!/usr/bin/env python3
"""Build the website pages around the app: the homepage (index.html) and one page per exam
(permit.html, cna.html, hha.html), plus site.js (language switch, app links, sharing).

The pages are written in English, the language search engines and link previews read; site.js swaps
the text to Kreyòl, French or Spanish in the browser. Exam names, chapters and question counts come
from the app (tools/site-data.js), so the pages never drift from it.

Run after changing the copy below or the app's exams:  python3 tools/make_pages.py
Shared styles live in site.css (edit it directly)."""
import datetime, hashlib, html, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://paskleapp.com/"
PLAY = "https://play.google.com/store/apps/details?id=app.lexcellent.paskle"
EXAMS = ["permit", "cna", "hha"]          # pages, in this order
SHOTS = {"home": "8-hha-en", "permit": "6-question-ht", "cna": "5-cna-fr", "hha": "7-hha-ht"}   # brand/screens; retake with the app in Kreyòl mode
ABBR = {"permit": {"ht": "PÈMI", "en": "permit", "fr": "permis", "es": "permiso", "pt": "permissão"},
        "cna": {"ht": "CNA", "en": "CNA", "fr": "CNA", "es": "CNA", "pt": "CNA"},
        "hha": {"ht": "HHA", "en": "HHA", "fr": "HHA", "es": "HHA", "pt": "HHA"}}

# Website copy: key -> (English, Kreyòl, Français, Español)
C = {
 "lang_label": ("Language", "Lang", "Langue", "Idioma"),
 "nav_exams": ("Exams", "Egzamen", "Examens", "Exámenes"),
 "nav_how": ("How it works", "Kijan li mache", "Comment ça marche", "Cómo funciona"),
 "nav_careers": ("Careers", "Karyè", "Carrières", "Carreras"),
 "nav_app": ("Android app", "Aplikasyon Android", "Appli Android", "App Android"),
 "lad_h": ("Where can your exam take you?", "Ki kote egzamen ou ka mennen w?", "Jusqu'où votre examen peut-il vous mener ?", "¿A dónde puede llevarle su examen?"),
 "lad_p": ("Each exam can be the first step on a career ladder. Pay is the Massachusetts median (Bureau of Labor Statistics, May 2025); open a job for its sources.",
           "Chak egzamen ka premye etap sou yon nechèl karyè. Salè a se medyàn Massachusetts (Bureau of Labor Statistics, me 2025); louvri yon travay pou w wè sous li yo.",
           "Chaque examen peut être le premier échelon d'une carrière. Le salaire est la médiane du Massachusetts (Bureau of Labor Statistics, mai 2025) ; ouvrez un métier pour voir ses sources.",
           "Cada examen puede ser el primer paso de una carrera. El pago es la mediana de Massachusetts (Bureau of Labor Statistics, mayo de 2025); abra un trabajo para ver sus fuentes."),
 "home_car_p": ("See 32 jobs in Massachusetts: what each one pays, what it takes and where it can lead. Every job page shows your path, step by step.",
           "Gade 32 travay nan Massachusetts: konbyen chak travay peye, sa li mande ak kote li ka mennen w. Chak paj travay montre w chemen ou, etap pa etap.",
           "Découvrez 32 métiers au Massachusetts : ce que chacun paie, ce qu'il exige et où il peut mener. Chaque page métier montre votre parcours, étape par étape.",
           "Vea 32 trabajos en Massachusetts: cuánto paga cada uno, qué requiere y a dónde puede llevarle. Cada página de trabajo muestra su camino, paso a paso."),
 "lad_btn": ("Explore all 32 jobs on the career map", "Gade tout 32 travay yo sou kat karyè a", "Explorer les 32 métiers sur la carte des carrières", "Explore los 32 trabajos en el mapa de carreras"),
 "lead_h": ("Where this exam can lead", "Kote egzamen sa a ka mennen w", "Où cet examen peut vous mener", "A dónde puede llevarle este examen"),
 "lead_btn": ("See every job it can lead to", "Gade tout travay li ka mennen w", "Voir tous les métiers où il peut mener", "Ver todos los trabajos a los que puede llevarle"),
 "lad_cna": ("CNA", "CNA", "CNA", "CNA"),
 "lad_lpn": ("LPN", "LPN", "LPN", "LPN"),
 "lad_rn": ("Registered nurse (RN)", "Enfimyè anrejistre (RN)", "Infirmier autorisé (RN)", "Enfermero registrado (RN)"),
 "lad_hha": ("Home health aide", "Ed swen a domisil", "Aide à domicile", "Auxiliar de salud en el hogar"),
 "lad_permit": ("Learner's permit", "Pèmi aprantisaj", "Permis d'apprenti", "Permiso de aprendiz"),
 "lad_lic": ("Driver's license", "Lisans kondui", "Permis de conduire", "Licencia de conducir"),
 "lad_lic_n": ("Class D license", "Lisans Klas D", "Permis de classe D", "Licencia clase D"),
 "lad_permit_n": ("Practice on Paskle", "Pratike sou Paskle", "Entraînez-vous sur Paskle", "Practique en Paskle"),
 "lad_truck": ("Truck driver (CDL)", "Chofè kamyon (CDL)", "Chauffeur poids lourd (CDL)", "Conductor de camión (CDL)"),
 "careers_h": ("Plan your next step", "Planifye pwochen etap ou", "Planifiez votre prochaine étape", "Planee su próximo paso"),
 "careers_p": ("See where a CNA, home health aide or driver's license can lead: jobs paying about $80,000 to $110,000 a year in Massachusetts, and what each one takes.",
               "Gade kote yon CNA, yon ed swen a domisil oswa yon lisans kondui ka mennen w: travay ki peye anviwon $80,000 rive $110,000 pa ane nan Massachusetts, ak sa chak travay mande.",
               "Découvrez où peuvent mener un poste de CNA, d'aide à domicile ou un permis de conduire : des emplois payés environ 80 000 à 110 000 $ par an au Massachusetts, et ce que chacun exige.",
               "Vea a dónde puede llevarle ser CNA, asistente de salud en el hogar o tener licencia de conducir: empleos que pagan entre unos $80,000 y $110,000 al año en Massachusetts, y lo que pide cada uno."),
 "careers_btn": ("See the career map", "Gade kat karyè a", "Voir la carte des carrières", "Ver el mapa de carreras"),
 "article_btn": ("Read: CNA to LPN in Massachusetts", "Li: soti CNA pou vin LPN nan Massachusetts", "Lire : de CNA à LPN au Massachusetts", "Leer: de CNA a LPN en Massachusetts"),
 "en_only": ("This page is in English for now. We're translating it.", "Paj sa a an Anglè pou kounye a. N ap tradui l.", "Cette page est en anglais pour l'instant. Nous la traduisons.", "Esta página está en inglés por ahora. La estamos traduciendo."),
 "open_app": ("Open the app", "Louvri aplikasyon an", "Ouvrir l'application", "Abrir la aplicación"),
 "hero_eyebrow": ("CNA · Home health aide · Massachusetts permit", "CNA · Ed swen a domisil · Pèmi Massachusetts", "CNA · Aide à domicile · Permis du Massachusetts", "CNA · Asistente de salud en el hogar · Permiso de Massachusetts"),
 "hero_h1": ("Pass your exam in the language you know best.", "Pase egzamen w nan lang ou pi konnen an.", "Réussissez votre examen dans la langue que vous connaissez le mieux.", "Apruebe su examen en el idioma que mejor conoce."),
 "hero_p": ("Free practice tests and study guides in Kreyòl, French, Spanish, Portuguese and English. The English is right beside every question, so you also learn the words you'll see on the real test.",
            "Tès pratik ak gid etid gratis an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè. Anglè a toujou bò kote chak kesyon, konsa ou aprann mo ou pral wè nan vrè egzamen an tou.",
            "Des tests d'entraînement et des guides d'étude gratuits en créole, français, espagnol, portugais et anglais. L'anglais est juste à côté de chaque question, pour apprendre aussi les mots du vrai examen.",
            "Exámenes de práctica y guías de estudio gratis en criollo, francés, español, portugués e inglés. El inglés está al lado de cada pregunta, para que también aprenda las palabras del examen real."),
 "cta_start": ("Start practicing free", "Kòmanse pratike gratis", "Commencer gratuitement", "Empezar a practicar gratis"),
 "cta_continue": ("Continue studying", "Kontinye etidye", "Continuer à étudier", "Seguir estudiando"),
 "play": ("Get it on Google Play", "Jwenn li sou Google Play", "Disponible sur Google Play", "Disponible en Google Play"),
 "cta_android": ("Get the Android app", "Pran aplikasyon Android lan", "Obtenir l'application Android", "Obtener la aplicación Android"),
 "hero_note": ("No sign-up needed · Works offline · No ads", "Pa bezwen kreye kont · Mache san entènèt · Pa gen piblisite", "Sans inscription · Fonctionne hors ligne · Sans publicité", "Sin registrarse · Funciona sin conexión · Sin anuncios"),
 "shot_alt": ("Paskle on a phone", "Paskle sou yon telefòn", "Paskle sur un téléphone", "Paskle en un teléfono"),
 "exams_h": ("Choose your exam", "Chwazi egzamen ou", "Choisissez votre examen", "Elija su examen"),
 "q_count": ("{n} practice questions", "{n} kesyon pratik", "{n} questions d'entraînement", "{n} preguntas de práctica"),
 "ch_count": ("{n} chapters", "{n} chapit", "{n} chapitres", "{n} capítulos"),
 "practice": ("Practice", "Pratike", "S'entraîner", "Practicar"),
 "details": ("Details", "Detay", "Détails", "Detalles"),
 "share": ("Share", "Pataje", "Partager", "Compartir"),
 "soon": ("Coming soon", "Byento", "Bientôt", "Próximamente"),
 "features_h": ("How Paskle helps", "Kijan Paskle ede w", "Comment Paskle vous aide", "Cómo le ayuda Paskle"),
 "f1_h": ("Study guides in plain language", "Gid etid ki klè", "Des guides d'étude clairs", "Guías de estudio claras"),
 "f1_p": ("Short chapters that teach what's on the test before you practice.", "Ti chapit kout ki montre w sa ki nan egzamen an anvan w pratike.", "De courts chapitres qui expliquent le contenu de l'examen avant de vous entraîner.", "Capítulos cortos que enseñan lo que viene en el examen antes de practicar."),
 "f2_h": ("Every answer explained", "Chak repons gen esplikasyon", "Chaque réponse expliquée", "Cada respuesta explicada"),
 "f2_p": ("See why an answer is right, with the source and page it comes from.", "Wè poukisa yon repons bon, ak sous la ak paj li soti a.", "Voyez pourquoi une réponse est juste, avec sa source et sa page.", "Vea por qué una respuesta es correcta, con su fuente y página."),
 "f3_h": ("The real exam format", "Menm fòma ak vrè egzamen an", "Le format du vrai examen", "El formato del examen real"),
 "f3_p": ("Timed practice exams with the same length and passing score, plus an estimated score.", "Egzamen pratik ak tan, menm longè ak menm nòt pou pase, plis yon nòt estime.", "Des examens chronométrés de même longueur et même note de passage, avec une note estimée.", "Exámenes cronometrados con la misma duración y nota para aprobar, y un puntaje estimado."),
 "f4_h": ("Learn the English words", "Aprann mo angle yo", "Apprenez les mots anglais", "Aprenda las palabras en inglés"),
 "f4_p": ("Key terms with their meaning in your language, and a quick word quiz.", "Mo kle yo ak sa yo vle di nan lang ou, ak yon ti quiz sou mo yo.", "Les termes clés avec leur sens dans votre langue, et un petit quiz.", "Términos clave con su significado en su idioma, y un breve cuestionario."),
 "f5_h": ("Listen to questions", "Koute kesyon yo", "Écoutez les questions", "Escuche las preguntas"),
 "f5_p": ("Hear each question read aloud in English.", "Tande chak kesyon li awotvwa an Anglè.", "Écoutez chaque question lue à voix haute en anglais.", "Escuche cada pregunta leída en voz alta en inglés."),
 "f6_h": ("Works offline", "Mache san entènèt", "Fonctionne hors ligne", "Funciona sin conexión"),
 "f6_p": ("After your first visit, study anywhere, even without internet.", "Apre premye vizit ou, etidye kote w vle, menm san entènèt.", "Après votre première visite, étudiez partout, même sans internet.", "Después de su primera visita, estudie donde sea, incluso sin internet."),
 "how_h": ("How it works", "Kijan li mache", "Comment ça marche", "Cómo funciona"),
 "s1": ("Pick your language and your exam.", "Chwazi lang ou ak egzamen ou.", "Choisissez votre langue et votre examen.", "Elija su idioma y su examen."),
 "s2": ("Read a short guide, then practice by topic.", "Li yon ti gid, epi pratike sijè pa sijè.", "Lisez un court guide, puis entraînez-vous par sujet.", "Lea una guía corta y luego practique por tema."),
 "s3": ("Take a timed practice exam to see if you're ready.", "Fè yon egzamen pratik ak tan pou w wè si w pare.", "Passez un examen chronométré pour voir si vous êtes prêt.", "Haga un examen cronometrado para ver si está listo."),
 "langs_h": ("Study in your language", "Etidye nan lang ou", "Étudiez dans votre langue", "Estudie en su idioma"),
 "langs_p": ("Switch languages anytime. The English stays beside every question.", "Chanje lang nenpòt lè. Anglè a rete bò kote chak kesyon.", "Changez de langue à tout moment. L'anglais reste à côté de chaque question.", "Cambie de idioma cuando quiera. El inglés sigue al lado de cada pregunta."),
 "share_h": ("Studying with a friend?", "W ap etidye ak yon zanmi?", "Vous étudiez avec un ami ?", "¿Estudia con un amigo?"),
 "share_p": ("Send them a link to the same practice. It's free for them too.", "Voye yon lyen ba yo pou menm pratik la. Li gratis pou yo tou.", "Envoyez-lui un lien vers le même entraînement. C'est gratuit pour lui aussi.", "Envíele un enlace a la misma práctica. También es gratis para él."),
 "share_btn": ("Share Paskle", "Pataje Paskle", "Partager Paskle", "Compartir Paskle"),
 "share_home": ("Free practice for the CNA, home health aide and Massachusetts permit tests, in Kreyòl, French, Spanish, Portuguese and English:",
                "Pratik gratis pou egzamen CNA, ed swen a domisil ak pèmi Massachusetts, an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè:",
                "Entraînement gratuit aux examens CNA, d'aide à domicile et du permis du Massachusetts, en créole, français, espagnol, portugais et anglais :",
                "Práctica gratis para los exámenes CNA, de asistente de salud en el hogar y del permiso de Massachusetts, en criollo, francés, español, portugués e inglés:"),
 "share_exam": ("I'm practicing for the {exam} test with Paskle. It's free, in Kreyòl, French, Spanish, Portuguese and English:",
                "M ap pratike pou egzamen {exam} la ak Paskle. Li gratis, an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè:",
                "Je m'entraîne pour l'examen {exam} avec Paskle. C'est gratuit, en créole, français, espagnol, portugais et anglais :",
                "Estoy practicando para el examen {exam} con Paskle. Es gratis, en criollo, francés, español, portugués e inglés:"),
 "copied": ("Link copied. Paste it in a message to a friend.", "Lyen an kopye. Kole l nan yon mesaj pou yon zanmi.", "Lien copié. Collez-le dans un message à un ami.", "Enlace copiado. Péguelo en un mensaje a un amigo."),
 "indep": ("Paskle is an independent study tool. It is not affiliated with the Massachusetts RMV, the Department of Public Health or any testing company. Content comes from free public sources, cited in the app.",
           "Paskle se yon zouti etid endepandan. Li pa gen okenn lyen ak RMV Massachusetts, Depatman Sante Piblik la oswa okenn konpayi egzamen. Kontni an soti nan sous piblik gratis, epi chak sous site nan aplikasyon an.",
           "Paskle est un outil d'étude indépendant, sans lien avec le RMV du Massachusetts, le département de la Santé publique ou un organisme d'examen. Le contenu provient de sources publiques gratuites, citées dans l'application.",
           "Paskle es una herramienta de estudio independiente, sin relación con el RMV de Massachusetts, el Departamento de Salud Pública ni ninguna empresa de exámenes. El contenido proviene de fuentes públicas gratuitas, citadas en la aplicación."),
 "privacy": ("Privacy", "Vi prive", "Confidentialité", "Privacidad"),
 "terms": ("Terms", "Kondisyon", "Conditions", "Términos"),
 "delete": ("Delete account", "Efase kont", "Supprimer le compte", "Eliminar cuenta"),
 "contact": ("Contact", "Kontak", "Contact", "Contacto"),
 # exam pages
 "ex_eyebrow": ("Free exam practice", "Pratik egzamen gratis", "Entraînement gratuit", "Práctica de examen gratis"),
 "ex_p": ("{n} practice questions with study guides, in Kreyòl, French, Spanish, Portuguese or English, with the English beside every question.",
          "{n} kesyon pratik ak gid etid, an Kreyòl, Fransè, Panyòl, Pòtigè oswa Anglè, ak Anglè a bò kote chak kesyon.",
          "{n} questions d'entraînement avec des guides d'étude, en créole, français, espagnol, portugais ou anglais, avec l'anglais à côté de chaque question.",
          "{n} preguntas de práctica con guías de estudio, en criollo, francés, español, portugués o inglés, con el inglés al lado de cada pregunta."),
 "ex_start": ("Start {code} practice", "Kòmanse pratik {code}", "Commencer l'entraînement {code}", "Empezar la práctica de {code}"),
 "ex_share": ("Share with a friend", "Pataje ak yon zanmi", "Partager avec un ami", "Compartir con un amigo"),
 "about_h": ("About the test", "Sou egzamen an", "À propos de l'examen", "Sobre el examen"),
 "mock": ("Paskle's practice exam: {n} questions in {min} minutes, {p}% to pass.", "Egzamen pratik Paskle a: {n} kesyon nan {min} minit, {p}% pou pase.", "Examen d'entraînement Paskle : {n} questions en {min} minutes, {p} % pour réussir.", "Examen de práctica de Paskle: {n} preguntas en {min} minutos, {p}% para aprobar."),
 "faq_line": ("Plus {n} answers about getting your Massachusetts permit and license.", "Plis {n} repons sou kijan pou w jwenn pèmi ak lisans ou Massachusetts.", "Et {n} réponses sur l'obtention du permis d'apprenti et du permis de conduire au Massachusetts.", "Además, {n} respuestas sobre cómo obtener su permiso y licencia en Massachusetts."),
 "inside_h": ("What you'll study", "Sa w pral etidye", "Ce que vous allez étudier", "Lo que va a estudiar"),
 "other_h": ("Other exams", "Lòt egzamen", "Autres examens", "Otros exámenes"),
 "all_exams": ("All exams", "Tout egzamen yo", "Tous les examens", "Todos los exámenes"),
}
# Português: key -> text. Kept apart from C so the four-column table above stays readable.
C_PT = {
 "lang_label": "Idioma",
 "nav_exams": "Provas",
 "nav_how": "Como funciona",
 "nav_careers": "Carreiras",
 "nav_app": "App Android",
 "lad_h": "Aonde sua prova pode levar você?",
 "lad_p": "Cada prova pode ser o primeiro degrau de uma carreira. O salário é a mediana de Massachusetts (Bureau of Labor Statistics, maio de 2025); abra uma profissão para ver as fontes.",
 "home_car_p": "Veja 32 profissões em Massachusetts: quanto cada uma paga, o que exige e aonde pode levar. Cada página de profissão mostra seu caminho, passo a passo.",
 "lad_btn": "Explore as 32 profissões no mapa de carreiras",
 "lead_h": "Aonde esta prova pode levar você",
 "lead_btn": "Ver todas as profissões a que ela pode levar",
 "lad_cna": "CNA",
 "lad_lpn": "LPN",
 "lad_rn": "Enfermeiro registrado (RN)",
 "lad_hha": "Auxiliar de saúde domiciliar",
 "lad_permit": "Permissão de aprendiz",
 "lad_lic": "Carteira de motorista",
 "lad_lic_n": "Carteira classe D",
 "lad_permit_n": "Pratique no Paskle",
 "lad_truck": "Motorista de caminhão (CDL)",
 "careers_h": "Planeje seu próximo passo",
 "careers_p": "Veja aonde um CNA, um auxiliar de saúde domiciliar ou uma carteira de motorista podem levar você: empregos que pagam cerca de $80,000 a $110,000 por ano em Massachusetts, e o que cada um exige.",
 "careers_btn": "Ver o mapa de carreiras",
 "article_btn": "Leia: de CNA a LPN em Massachusetts",
 "en_only": "Esta página está em inglês por enquanto. Estamos traduzindo.",
 "open_app": "Abrir o aplicativo",
 "hero_eyebrow": "CNA · Auxiliar de saúde domiciliar · Permissão de Massachusetts",
 "hero_h1": "Passe na sua prova no idioma que você conhece melhor.",
 "hero_p": "Simulados e guias de estudo gratuitos em crioulo haitiano, francês, espanhol, português e inglês. O inglês fica ao lado de cada pergunta, para você aprender também as palavras da prova real.",
 "cta_start": "Comece a praticar grátis",
 "cta_continue": "Continuar estudando",
 "play": "Disponível no Google Play",
 "cta_android": "Baixar o app para Android",
 "hero_note": "Sem cadastro · Funciona offline · Sem anúncios",
 "shot_alt": "Paskle em um celular",
 "exams_h": "Escolha sua prova",
 "q_count": "{n} perguntas de prática",
 "ch_count": "{n} capítulos",
 "practice": "Praticar",
 "details": "Detalhes",
 "share": "Compartilhar",
 "soon": "Em breve",
 "features_h": "Como o Paskle ajuda",
 "f1_h": "Guias de estudo claros",
 "f1_p": "Capítulos curtos que ensinam o que cai na prova antes de você praticar.",
 "f2_h": "Cada resposta explicada",
 "f2_p": "Veja por que uma resposta está certa, com a fonte e a página de onde ela vem.",
 "f3_h": "O formato da prova real",
 "f3_p": "Simulados cronometrados com o mesmo tamanho e a mesma nota para passar, mais uma nota estimada.",
 "f4_h": "Aprenda as palavras em inglês",
 "f4_p": "Termos-chave com o significado no seu idioma, e um quiz rápido de palavras.",
 "f5_h": "Ouça as perguntas",
 "f5_p": "Ouça cada pergunta lida em voz alta em inglês.",
 "f6_h": "Funciona offline",
 "f6_p": "Depois da primeira visita, estude em qualquer lugar, mesmo sem internet.",
 "how_h": "Como funciona",
 "s1": "Escolha seu idioma e sua prova.",
 "s2": "Leia um guia curto e depois pratique por tema.",
 "s3": "Faça um simulado cronometrado para ver se está pronto.",
 "langs_h": "Estude no seu idioma",
 "langs_p": "Troque de idioma quando quiser. O inglês continua ao lado de cada pergunta.",
 "share_h": "Estudando com um amigo?",
 "share_p": "Envie um link para a mesma prática. Também é grátis para ele.",
 "share_btn": "Compartilhar o Paskle",
 "share_home": "Prática grátis para as provas de CNA, auxiliar de saúde domiciliar e permissão de Massachusetts, em crioulo haitiano, francês, espanhol, português e inglês:",
 "share_exam": "Estou praticando para a prova {exam} com o Paskle. É grátis, em crioulo haitiano, francês, espanhol, português e inglês:",
 "copied": "Link copiado. Cole em uma mensagem para um amigo.",
 "indep": "O Paskle é uma ferramenta de estudo independente. Não tem vínculo com o RMV de Massachusetts, o Departamento de Saúde Pública nem nenhuma empresa de provas. O conteúdo vem de fontes públicas gratuitas, citadas no aplicativo.",
 "privacy": "Privacidade",
 "terms": "Termos",
 "delete": "Excluir conta",
 "contact": "Contato",
 "ex_eyebrow": "Prática grátis para a prova",
 "ex_p": "{n} perguntas de prática com guias de estudo, em crioulo haitiano, francês, espanhol, português ou inglês, com o inglês ao lado de cada pergunta.",
 "ex_start": "Começar a prática de {code}",
 "ex_share": "Compartilhar com um amigo",
 "about_h": "Sobre a prova",
 "mock": "Simulado do Paskle: {n} perguntas em {min} minutos, {p}% para passar.",
 "faq_line": "Mais {n} respostas sobre como tirar sua permissão e sua carteira em Massachusetts.",
 "inside_h": "O que você vai estudar",
 "other_h": "Outras provas",
 "all_exams": "Todas as provas"
}

LANGS = ["en", "ht", "fr", "es", "pt"]
LANG_NAMES = [("ht", "Kreyòl"), ("fr", "Français"), ("es", "Español"), ("pt", "Português"), ("en", "English")]
MODE_NAMES = ["Kreyòl + English", "Français + English", "Español + English", "Português + English", "English"]

META = {
 "home": ("Paskle: free CNA, HHA and Massachusetts permit practice in Kreyòl, French and Spanish",
          "Free practice tests and study guides for the CNA, home health aide and Massachusetts learner's permit exams, in Kreyòl, French, Spanish, Portuguese and English, with the English beside every question."),
 "permit": ("Massachusetts permit practice test in Kreyòl, French and Spanish | Paskle",
            "Free Massachusetts learner's permit practice: questions from the Massachusetts Driver's Manual, road signs and a timed practice test, in Kreyòl, French, Spanish, Portuguese and English."),
 "cna": ("CNA practice test in Kreyòl, French and Spanish | Paskle",
         "Free CNA practice for the Massachusetts written exam: questions by topic, study guides and a timed 60-question practice exam, in Kreyòl, French, Spanish, Portuguese and English."),
 "hha": ("Home health aide (HHA) practice in Kreyòl, French and Spanish | Paskle",
         "Free home health aide practice covering all 14 federal training subjects, with study guides and a practice exam, in Kreyòl, French, Spanish, Portuguese and English."),
}

esc = lambda s: html.escape(str(s), quote=True)


def load_data():
    out = subprocess.run(["node", os.path.join(ROOT, "tools", "site-data.js"), ROOT], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def build_dict(D):
    d = {l: {} for l in LANGS}
    missing = sorted(set(C) - set(C_PT))
    if missing:
        sys.exit("make_pages.py: C_PT is missing Portuguese for: " + ", ".join(missing))
    for k, v in C.items():
        for i, l in enumerate(LANGS[:4]):
            d[l][k] = v[i]
        d["pt"][k] = C_PT[k]
    R = json.load(open(os.path.join(ROOT, "content", "careers", "careers.json"), encoding="utf-8"))["roles"]
    med = {"en": "median", "ht": "medyàn", "fr": "médiane", "es": "mediana", "pt": "mediana"}
    for k in ("cna", "lpn", "rn", "hha", "truck"):
        n = R[k]["pay"]["median"]
        for l in LANGS:
            m = "{:,}".format(n).replace(",", "\u202f") + "\u00a0$" if l == "fr" else "${:,}".format(n)
            d[l]["pay." + k] = f"{m} {med[l]}"
        d["en"]["slug." + k] = R[k]["slug"]
    for t, x in D.items():
        if t == "faq":
            continue
        for l in LANGS:
            d[l][t + ".name"] = x["name"][l]
            if x["fact"]:
                d[l][t + ".fact"] = x["fact"][l]
            for i, c in enumerate(x["chapters"]):
                d[l][f"{t}.ch{i}"] = c[l]
            if t in ABBR:
                d[l][t + ".abbr"] = ABBR[t][l]
    return d


def T(d, key, **kw):
    """English text for the static page, with its data-t hook; placeholders come from data-* attributes."""
    s = d["en"][key]
    for k, v in kw.items():
        s = s.replace("{" + k + "}", str(v))
    attrs = "".join(f' data-{k}="{esc(v)}"' for k, v in kw.items())
    return f'data-t="{key}"{attrs}>{esc(s)}'


def head(page, title, desc, url):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#13213D">
<link rel="icon" href="icons/favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="icons/icon-192.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Paskle">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}brand/og-image.png">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v={VER}">
<script>if(matchMedia("(display-mode: standalone)").matches||navigator.standalone)location.replace("/app")</script>
</head>
<body data-page="{page}">
'''


def header(d):
    opts = "".join(f'<option value="{c}">{n}</option>' for c, n in LANG_NAMES)
    return f'''<header class="top"><div class="wrap bar">
<a class="logo" href="./"><img src="brand/paskle-logo-header.png" alt="Paskle" width="600" height="234"></a>
<nav class="links"><a href="./#exams" {T(d,"nav_exams")}</a><a href="careers" {T(d,"nav_careers")}</a><a href="{PLAY}" rel="noopener" {T(d,"nav_app")}</a></nav>
<label class="lang"><span class="sr" {T(d,"lang_label")}</span><select id="lang" aria-label="Language">{opts}</select></label>
<a class="btn small" data-app="" href="/app" {T(d,"open_app")}</a>
</div></header>
'''


def phone(shot, d):
    return f'<div class="phone"><img src="brand/screens/{shot}.png" width="540" height="960" alt="{esc(d["en"]["shot_alt"])}" data-ta="shot_alt" loading="eager"></div>'


LADDERS = {"cna": ["cna", "lpn", "rn"], "hha": ["hha", "cna", "lpn"], "permit": ["permit", "lic", "truck"]}
FROM = {"cna": "cna", "hha": "hha", "permit": "license"}


def ladder(t, d):
    """A short career ladder that starts with an exam; pay and job links come from the career data."""
    lis = []
    for k in LADDERS[t]:
        if k == "permit":
            lis.append(f'<li><a href="permit"><b {T(d,"lad_permit")}</b><span {T(d,"lad_permit_n")}</span></a></li>')
        elif k == "lic":
            lis.append(f'<li><span class="nolink"><b {T(d,"lad_lic")}</b><span {T(d,"lad_lic_n")}</span></span></li>')
        else:
            lis.append(f'<li><a href="careers/{d["en"]["slug." + k]}"><b {T(d,"lad_" + k)}</b><span {T(d,"pay." + k)}</span></a></li>')
    return f'<ol class="xladder">{"".join(lis)}</ol>'


def share_icon():
    return '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>'


def footer(d):
    return f'''<footer class="foot"><div class="wrap">
<p class="indep" {T(d,"indep")}</p>
<p class="playrow"><a class="btn ghost" href="{PLAY}" rel="noopener" {T(d,"play")}</a></p>
<nav><a href="careers" {T(d,"nav_careers")}</a><a href="privacy.html" {T(d,"privacy")}</a><a href="terms.html" {T(d,"terms")}</a><a href="delete-account.html" {T(d,"delete")}</a><a href="mailto:support@paskleapp.com" {T(d,"contact")}</a></nav>
<p class="copy">© {datetime.date.today().year} Paskle</p>
</div></footer>
<div id="toast" role="status" aria-live="polite"></div>
<script src="config.js?v={VER}"></script>
<script src="site.js?v={VER}"></script>
</body>
</html>
'''


def exam_card(t, x, d):
    meta = f'<span {T(d,"q_count",n=x["questions"])}</span>'
    if x["chapters"]:
        meta += f' · <span {T(d,"ch_count",n=len(x["chapters"]))}</span>'
    return f'''<article class="exam">
<span class="code" {T(d,t+".abbr")}</span>
<h3><a href="{t}" {T(d,t+".name")}</a></h3>
<p class="meta">{meta}</p>
<p {T(d,t+".fact")}</p>
<div class="row"><a class="btn" data-app="{t}" href="/app?exam={t}" {T(d,"practice")}</a><a class="btn ghost" href="{t}" {T(d,"details")}</a><button type="button" class="btn ghost icon" data-share="{t}">{share_icon()}<span {T(d,"share")}</span></button></div>
</article>'''


def home(D, d):
    cards = "\n".join(exam_card(t, D[t], d) for t in EXAMS)
    soon = "".join(f'<article class="exam soon"><span class="code">{esc(x["code"])}</span><h3 {T(d,t+".name")}</h3><p><span class="pill" {T(d,"soon")}</span></p></article>' for t, x in D.items() if t != "faq" and x["soon"])
    feats = "".join(f'<div class="feat"><h3 {T(d,f"f{i}_h")}</h3><p {T(d,f"f{i}_p")}</p></div>' for i in range(1, 7))
    modes = "".join(f'<li lang="{c}">{esc(n)}</li>' for c, n in zip(["ht", "fr", "es", "pt", "en"], MODE_NAMES))
    title, desc = META["home"]
    return head("home", title, desc, SITE) + header(d) + f'''<main>
<section class="hero"><div class="wrap grid">
<div class="copy">
<p class="eyebrow" {T(d,"hero_eyebrow")}</p>
<h1 {T(d,"hero_h1")}</h1>
<p class="lead" {T(d,"hero_p")}</p>
<div class="row"><a class="btn big" id="cta" data-app="" href="/app" {T(d,"cta_start")}</a><a class="btn ghost big" href="{PLAY}" rel="noopener" {T(d,"cta_android")}</a></div>
<p class="note" {T(d,"hero_note")}</p>
</div>
{phone(SHOTS["home"], d)}
</div></section>

<section id="exams" class="band"><div class="wrap">
<h2 {T(d,"exams_h")}</h2>
<div class="exams">
{cards}
{soon}
</div></div></section>

<section class="band alt" id="careers"><div class="wrap">
<h2 {T(d,"careers_h")}</h2>
<p class="muted" {T(d,"home_car_p")}</p>
<div class="row"><a class="btn big" href="careers#explore" {T(d,"lad_btn")}</a><a class="btn ghost big" href="cna-to-lpn-massachusetts" {T(d,"article_btn")}</a></div>
</div></section>

<section class="band alt"><div class="wrap">
<h2 {T(d,"features_h")}</h2>
<div class="feats">{feats}</div>
</div></section>

<section id="how" class="band"><div class="wrap two">
<div><h2 {T(d,"how_h")}</h2>
<ol class="steps"><li {T(d,"s1")}</li><li {T(d,"s2")}</li><li {T(d,"s3")}</li></ol></div>
<div><h2 {T(d,"langs_h")}</h2><p {T(d,"langs_p")}</p><ul class="modes">{modes}</ul></div>
</div></section>


<section class="band"><div class="wrap sharebox">
<div><h2 {T(d,"share_h")}</h2><p {T(d,"share_p")}</p></div>
<button type="button" class="btn big icon" data-share="">{share_icon()}<span {T(d,"share_btn")}</span></button>
</div></section>
</main>
''' + footer(d)


def exam_page(t, D, d):
    x = D[t]
    title, desc = META[t]
    facts = f'<li {T(d,t+".fact")}</li>'
    if x["exam"] and x["pass"]:
        facts += f'<li {T(d,"mock",n=x["exam"]["n"],min=x["exam"]["min"],p=round(x["pass"]*100))}</li>'
    if t == "permit" and D["faq"]["permit"]:
        facts += f'<li {T(d,"faq_line",n=D["faq"]["permit"])}</li>'
    chs = "".join(f'<li {T(d,f"{t}.ch{i}")}</li>' for i in range(len(x["chapters"])))
    others = "".join(f'<a class="other" href="{o}"><span class="code" {T(d,o+".abbr")}</span><span {T(d,o+".name")}</span></a>' for o in EXAMS if o != t)
    return head(t, title, desc, SITE + t) + header(d) + f'''<main>
<section class="hero"><div class="wrap grid">
<div class="copy">
<p class="eyebrow" {T(d,"ex_eyebrow")}</p>
<h1 {T(d,t+".name")}</h1>
<p class="lead" {T(d,"ex_p",n=x["questions"])}</p>
<div class="row"><a class="btn big" data-app="{t}" href="/app?exam={t}" {T(d,"ex_start",code=d["en"][t+".abbr"])}</a><a class="btn ghost big" href="{PLAY}" rel="noopener" {T(d,"cta_android")}</a><button type="button" class="btn ghost big icon" data-share="{t}">{share_icon()}<span {T(d,"ex_share")}</span></button></div>
<p class="note" {T(d,"hero_note")}</p>
</div>
{phone(SHOTS[t], d)}
</div></section>

<section class="band"><div class="wrap two">
<div><h2 {T(d,"about_h")}</h2><ul class="facts">{facts}</ul></div>
<div><h2 {T(d,"inside_h")}</h2><ol class="chapters">{chs}</ol></div>
</div></section>

<section class="band alt" id="careers"><div class="wrap">
<h2 {T(d,"lead_h")}</h2>
<p class="muted" {T(d,"lad_p")}</p>
{ladder(t, d)}
<div class="row"><a class="btn" href="careers?from={FROM[t]}#explore" {T(d,"lead_btn")}</a></div>
</div></section>

<section class="band"><div class="wrap">
<h2 {T(d,"other_h")}</h2>
<div class="others">{others}<a class="other" href="./"><span {T(d,"all_exams")}</span></a></div>
</div></section>
</main>
''' + footer(d)


def main():
    global VER
    D = load_data()
    for t in EXAMS:
        assert t in D and not D[t]["soon"], t
    d = build_dict(D)
    # cache-busting tag for site.css and site.js: changes whenever either (or the copy) changes
    h = hashlib.md5(json.dumps(d, sort_keys=True).encode())
    for f in ("site.css", "tools/site.template.js", "config.js"):
        h.update(open(os.path.join(ROOT, f), "rb").read())
    VER = h.hexdigest()[:8]
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(home(D, d))
    for t in EXAMS:
        open(os.path.join(ROOT, t + ".html"), "w", encoding="utf-8").write(exam_page(t, D, d))
    js = open(os.path.join(ROOT, "tools", "site.template.js"), encoding="utf-8").read()
    js = js.replace("/*DICT*/{}", json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    open(os.path.join(ROOT, "site.js"), "w", encoding="utf-8").write(js)
    print("Wrote index.html,", ", ".join(t + ".html" for t in EXAMS), "and site.js")


VER = "1"
if __name__ == "__main__":
    main()
