/* Paskle website: language switch, links into the app, and sharing.
   Made by tools/make_pages.py from tools/site.template.js. Do not edit site.js: edit the template and run the tool. */
(function () {
  "use strict";
  var D = {"en":{"lang_label":"Language","nav_exams":"Exams","nav_how":"How it works","nav_careers":"Careers","nav_app":"Android app","lad_h":"Where can your exam take you?","lad_p":"Each exam can be the first step on a career ladder. Pay is the Massachusetts median (Bureau of Labor Statistics, May 2025); open a job for its sources.","home_car_p":"See 32 jobs in Massachusetts: what each one pays, what it takes and where it can lead. Every job page shows your path, step by step.","lad_btn":"Explore all 32 jobs on the career map","lead_h":"Where this exam can lead","lead_btn":"See every job it can lead to","lad_cna":"CNA","lad_lpn":"LPN","lad_rn":"Registered nurse (RN)","lad_hha":"Home health aide","lad_permit":"Learner's permit","lad_lic":"Driver's license","lad_lic_n":"Class D license","lad_permit_n":"Practice on Paskle","lad_truck":"Truck driver (CDL)","careers_h":"Plan your next step","careers_p":"See where a CNA, home health aide or driver's license can lead: jobs paying about $80,000 to $110,000 a year in Massachusetts, and what each one takes.","careers_btn":"See the career map","article_btn":"Read: CNA to LPN in Massachusetts","en_only":"This page is in English for now. We're translating it.","open_app":"Open the app","hero_eyebrow":"CNA · Home health aide · Massachusetts permit","hero_h1":"Pass your exam in the language you know best.","hero_p":"Free practice tests and study guides in Kreyòl, French, Spanish, Portuguese and English. The English is right beside every question, so you also learn the words you'll see on the real test.","cta_start":"Start practicing free","cta_continue":"Continue studying","play":"Get it on Google Play","cta_android":"Get the Android app","hero_note":"No sign-up needed · Works offline · No ads","shot_alt":"Paskle on a phone","exams_h":"Choose your exam","q_count":"{n} practice questions","ch_count":"{n} chapters","practice":"Practice","details":"Details","share":"Share","soon":"Coming soon","features_h":"How Paskle helps","f1_h":"Study guides in plain language","f1_p":"Short chapters that teach what's on the test before you practice.","f2_h":"Every answer explained","f2_p":"See why an answer is right, with the source and page it comes from.","f3_h":"The real exam format","f3_p":"Timed practice exams with the same length and passing score, plus an estimated score.","f4_h":"Learn the English words","f4_p":"Key terms with their meaning in your language, and a quick word quiz.","f5_h":"Listen to questions","f5_p":"Hear each question read aloud in English.","f6_h":"Works offline","f6_p":"After your first visit, study anywhere, even without internet.","how_h":"How it works","s1":"Pick your language and your exam.","s2":"Read a short guide, then practice by topic.","s3":"Take a timed practice exam to see if you're ready.","langs_h":"Study in your language","langs_p":"Switch languages anytime. The English stays beside every question.","share_h":"Studying with a friend?","share_p":"Send them a link to the same practice. It's free for them too.","share_btn":"Share Paskle","share_home":"Free practice for the CNA, home health aide and Massachusetts permit tests, in Kreyòl, French, Spanish, Portuguese and English:","share_exam":"I'm practicing for the {exam} test with Paskle. It's free, in Kreyòl, French, Spanish, Portuguese and English:","copied":"Link copied. Paste it in a message to a friend.","indep":"Paskle is an independent study tool. It is not affiliated with the Massachusetts RMV, the Department of Public Health or any testing company. Content comes from free public sources, cited in the app.","privacy":"Privacy","terms":"Terms","delete":"Delete account","contact":"Contact","ex_eyebrow":"Free exam practice","ex_p":"{n} practice questions with study guides, in Kreyòl, French, Spanish, Portuguese or English, with the English beside every question.","ex_start":"Start {code} practice","ex_share":"Share with a friend","about_h":"About the test","mock":"Paskle's practice exam: {n} questions in {min} minutes, {p}% to pass.","faq_line":"Plus {n} answers about getting your Massachusetts permit and license.","inside_h":"What you'll study","other_h":"Other exams","all_exams":"All exams","pay.cna":"$46,680 median","slug.cna":"certified-nursing-assistant","pay.lpn":"$80,220 median","slug.lpn":"licensed-practical-nurse","pay.rn":"$104,550 median","slug.rn":"registered-nurse","pay.hha":"$40,910 median","slug.hha":"home-health-aide","pay.truck":"$63,030 median","slug.truck":"truck-driver-cdl","cna.name":"Certified Nursing Assistant","cna.fact":"MA written exam: 60 questions, 60 minutes","cna.ch0":"Infection control","cna.ch1":"Your role in a nursing home","cna.ch2":"Mental health and dementia","cna.ch3":"Common diseases","cna.ch4":"Restraints and restraint alternatives","cna.ch5":"Measuring and recording","cna.ch6":"End-of-life care","cna.abbr":"CNA","hha.name":"Home Health Aide","hha.fact":"14 federal subjects (42 CFR 484.80): written or oral, plus skills an RN observes","hha.ch0":"Your role, scope and communication","hha.ch1":"Observing, reporting and documenting","hha.ch2":"Temperature, pulse and respiration","hha.ch3":"Infection control in the client's home","hha.ch4":"Body functions and changes to report","hha.ch5":"A clean, safe and healthy home","hha.ch6":"Recognizing and handling emergencies","hha.ch7":"Client needs, rights and protection from abuse","hha.ch8":"Personal hygiene and grooming","hha.ch9":"Safe transfer and ambulation","hha.ch10":"Range of motion and positioning","hha.ch11":"Nutrition and fluid intake","hha.ch12":"Recognizing and reporting skin changes","hha.ch13":"Other tasks, medications and staying qualified","hha.abbr":"HHA","permit.name":"Massachusetts Learner's Permit","permit.fact":"RMV test: 25 questions, 18 to pass, available in Haitian Creole","permit.ch0":"Your permit, the test and the Junior Operator law","permit.ch1":"Safety first","permit.ch2":"Sharing the road","permit.ch3":"Violations and suspensions","permit.ch4":"Alcohol, drugs and driving","permit.ch5":"Signals, signs and pavement markings","permit.ch6":"Speed, lanes, turns and right-of-way","permit.ch7":"Emergencies, police stops and crashes","permit.abbr":"permit","cdl.name":"Commercial Driver's License","cdl.fact":"General knowledge: 50 questions, 80% to pass"},"ht":{"lang_label":"Lang","nav_exams":"Egzamen","nav_how":"Kijan li mache","nav_careers":"Karyè","nav_app":"Aplikasyon Android","lad_h":"Ki kote egzamen ou ka mennen w?","lad_p":"Chak egzamen ka premye etap sou yon nechèl karyè. Salè a se medyàn Massachusetts (Bureau of Labor Statistics, me 2025); louvri yon travay pou w wè sous li yo.","home_car_p":"Gade 32 travay nan Massachusetts: konbyen chak travay peye, sa li mande ak kote li ka mennen w. Chak paj travay montre w chemen ou, etap pa etap.","lad_btn":"Gade tout 32 travay yo sou kat karyè a","lead_h":"Kote egzamen sa a ka mennen w","lead_btn":"Gade tout travay li ka mennen w","lad_cna":"CNA","lad_lpn":"LPN","lad_rn":"Enfimyè anrejistre (RN)","lad_hha":"Ed swen a domisil","lad_permit":"Pèmi aprantisaj","lad_lic":"Lisans kondui","lad_lic_n":"Lisans Klas D","lad_permit_n":"Pratike sou Paskle","lad_truck":"Chofè kamyon (CDL)","careers_h":"Planifye pwochen etap ou","careers_p":"Gade kote yon CNA, yon ed swen a domisil oswa yon lisans kondui ka mennen w: travay ki peye anviwon $80,000 rive $110,000 pa ane nan Massachusetts, ak sa chak travay mande.","careers_btn":"Gade kat karyè a","article_btn":"Li: soti CNA pou vin LPN nan Massachusetts","en_only":"Paj sa a an Anglè pou kounye a. N ap tradui l.","open_app":"Louvri aplikasyon an","hero_eyebrow":"CNA · Ed swen a domisil · Pèmi Massachusetts","hero_h1":"Pase egzamen w nan lang ou pi konnen an.","hero_p":"Tès pratik ak gid etid gratis an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè. Anglè a toujou bò kote chak kesyon, konsa ou aprann mo ou pral wè nan vrè egzamen an tou.","cta_start":"Kòmanse pratike gratis","cta_continue":"Kontinye etidye","play":"Jwenn li sou Google Play","cta_android":"Pran aplikasyon Android lan","hero_note":"Pa bezwen kreye kont · Mache san entènèt · Pa gen piblisite","shot_alt":"Paskle sou yon telefòn","exams_h":"Chwazi egzamen ou","q_count":"{n} kesyon pratik","ch_count":"{n} chapit","practice":"Pratike","details":"Detay","share":"Pataje","soon":"Byento","features_h":"Kijan Paskle ede w","f1_h":"Gid etid ki klè","f1_p":"Ti chapit kout ki montre w sa ki nan egzamen an anvan w pratike.","f2_h":"Chak repons gen esplikasyon","f2_p":"Wè poukisa yon repons bon, ak sous la ak paj li soti a.","f3_h":"Menm fòma ak vrè egzamen an","f3_p":"Egzamen pratik ak tan, menm longè ak menm nòt pou pase, plis yon nòt estime.","f4_h":"Aprann mo angle yo","f4_p":"Mo kle yo ak sa yo vle di nan lang ou, ak yon ti quiz sou mo yo.","f5_h":"Koute kesyon yo","f5_p":"Tande chak kesyon li awotvwa an Anglè.","f6_h":"Mache san entènèt","f6_p":"Apre premye vizit ou, etidye kote w vle, menm san entènèt.","how_h":"Kijan li mache","s1":"Chwazi lang ou ak egzamen ou.","s2":"Li yon ti gid, epi pratike sijè pa sijè.","s3":"Fè yon egzamen pratik ak tan pou w wè si w pare.","langs_h":"Etidye nan lang ou","langs_p":"Chanje lang nenpòt lè. Anglè a rete bò kote chak kesyon.","share_h":"W ap etidye ak yon zanmi?","share_p":"Voye yon lyen ba yo pou menm pratik la. Li gratis pou yo tou.","share_btn":"Pataje Paskle","share_home":"Pratik gratis pou egzamen CNA, ed swen a domisil ak pèmi Massachusetts, an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè:","share_exam":"M ap pratike pou egzamen {exam} la ak Paskle. Li gratis, an Kreyòl, Fransè, Panyòl, Pòtigè ak Anglè:","copied":"Lyen an kopye. Kole l nan yon mesaj pou yon zanmi.","indep":"Paskle se yon zouti etid endepandan. Li pa gen okenn lyen ak RMV Massachusetts, Depatman Sante Piblik la oswa okenn konpayi egzamen. Kontni an soti nan sous piblik gratis, epi chak sous site nan aplikasyon an.","privacy":"Vi prive","terms":"Kondisyon","delete":"Efase kont","contact":"Kontak","ex_eyebrow":"Pratik egzamen gratis","ex_p":"{n} kesyon pratik ak gid etid, an Kreyòl, Fransè, Panyòl, Pòtigè oswa Anglè, ak Anglè a bò kote chak kesyon.","ex_start":"Kòmanse pratik {code}","ex_share":"Pataje ak yon zanmi","about_h":"Sou egzamen an","mock":"Egzamen pratik Paskle a: {n} kesyon nan {min} minit, {p}% pou pase.","faq_line":"Plis {n} repons sou kijan pou w jwenn pèmi ak lisans ou Massachusetts.","inside_h":"Sa w pral etidye","other_h":"Lòt egzamen","all_exams":"Tout egzamen yo","pay.cna":"$46,680 medyàn","pay.lpn":"$80,220 medyàn","pay.rn":"$104,550 medyàn","pay.hha":"$40,910 medyàn","pay.truck":"$63,030 medyàn","cna.name":"Asistan Enfimyè Sètifye","cna.fact":"Egzamen ekri MA: 60 kesyon, 60 minit","cna.ch0":"Kontwòl enfeksyon","cna.ch1":"Wòl ou nan yon mezon retrèt","cna.ch2":"Sante mantal ak demans","cna.ch3":"Maladi ki komen","cna.ch4":"Mare moun ak lòt solisyon","cna.ch5":"Mezire ak ekri","cna.ch6":"Swen nan fen lavi","cna.abbr":"CNA","hha.name":"Ed Swen a Domisil (HHA)","hha.fact":"14 sijè federal (42 CFR 484.80): ekri oswa oral, plis konpetans yon RN gade","hha.ch0":"Wòl ou, limit travay ou ak kominikasyon","hha.ch1":"Obsève, rapòte ak ekri","hha.ch2":"Tanperati, pou ak respirasyon","hha.ch3":"Kontwòl enfeksyon lakay kliyan an","hha.ch4":"Kijan kò a mache ak chanjman pou w rapòte","hha.ch5":"Yon kay pwòp, an sekirite ak an sante","hha.ch6":"Rekonèt ijans epi aji","hha.ch7":"Bezwen kliyan an, dwa l ak pwoteksyon kont abi","hha.ch8":"Ijyèn pèsonèl ak abiman","hha.ch9":"Transfè ak mache an sekirite","hha.ch10":"Ranje mouvman ak pozisyon","hha.ch11":"Manje ak likid","hha.ch12":"Rekonèt ak rapòte chanjman nan po","hha.ch13":"Lòt travay, medikaman ak règ pou rete kalifye","hha.abbr":"HHA","permit.name":"Pèmi Kondui Massachusetts","permit.fact":"Egzamen RMV: 25 kesyon, 18 bon pou pase, disponib an Kreyòl","permit.ch0":"Pèmi apranti w, egzamen an ak lwa Jèn Chofè a","permit.ch1":"Sekirite an premye","permit.ch2":"Pataje wout la","permit.ch3":"Vyolasyon ak sispansyon","permit.ch4":"Alkòl, dwòg ak kondui","permit.ch5":"Limyè sikilasyon, siy ak liy sou wout","permit.ch6":"Vitès, vwa, vire ak dwa de pasaj","permit.ch7":"Ijans, lè lapolis kanpe w, ak aksidan","permit.abbr":"PÈMI","cdl.name":"Lisans Chofè Komèsyal","cdl.fact":"Konesans jeneral: 50 kesyon, 80% pou pase"},"fr":{"lang_label":"Langue","nav_exams":"Examens","nav_how":"Comment ça marche","nav_careers":"Carrières","nav_app":"Appli Android","lad_h":"Jusqu'où votre examen peut-il vous mener ?","lad_p":"Chaque examen peut être le premier échelon d'une carrière. Le salaire est la médiane du Massachusetts (Bureau of Labor Statistics, mai 2025) ; ouvrez un métier pour voir ses sources.","home_car_p":"Découvrez 32 métiers au Massachusetts : ce que chacun paie, ce qu'il exige et où il peut mener. Chaque page métier montre votre parcours, étape par étape.","lad_btn":"Explorer les 32 métiers sur la carte des carrières","lead_h":"Où cet examen peut vous mener","lead_btn":"Voir tous les métiers où il peut mener","lad_cna":"CNA","lad_lpn":"LPN","lad_rn":"Infirmier autorisé (RN)","lad_hha":"Aide à domicile","lad_permit":"Permis d'apprenti","lad_lic":"Permis de conduire","lad_lic_n":"Permis de classe D","lad_permit_n":"Entraînez-vous sur Paskle","lad_truck":"Chauffeur poids lourd (CDL)","careers_h":"Planifiez votre prochaine étape","careers_p":"Découvrez où peuvent mener un poste de CNA, d'aide à domicile ou un permis de conduire : des emplois payés environ 80 000 à 110 000 $ par an au Massachusetts, et ce que chacun exige.","careers_btn":"Voir la carte des carrières","article_btn":"Lire : de CNA à LPN au Massachusetts","en_only":"Cette page est en anglais pour l'instant. Nous la traduisons.","open_app":"Ouvrir l'application","hero_eyebrow":"CNA · Aide à domicile · Permis du Massachusetts","hero_h1":"Réussissez votre examen dans la langue que vous connaissez le mieux.","hero_p":"Des tests d'entraînement et des guides d'étude gratuits en créole, français, espagnol, portugais et anglais. L'anglais est juste à côté de chaque question, pour apprendre aussi les mots du vrai examen.","cta_start":"Commencer gratuitement","cta_continue":"Continuer à étudier","play":"Disponible sur Google Play","cta_android":"Obtenir l'application Android","hero_note":"Sans inscription · Fonctionne hors ligne · Sans publicité","shot_alt":"Paskle sur un téléphone","exams_h":"Choisissez votre examen","q_count":"{n} questions d'entraînement","ch_count":"{n} chapitres","practice":"S'entraîner","details":"Détails","share":"Partager","soon":"Bientôt","features_h":"Comment Paskle vous aide","f1_h":"Des guides d'étude clairs","f1_p":"De courts chapitres qui expliquent le contenu de l'examen avant de vous entraîner.","f2_h":"Chaque réponse expliquée","f2_p":"Voyez pourquoi une réponse est juste, avec sa source et sa page.","f3_h":"Le format du vrai examen","f3_p":"Des examens chronométrés de même longueur et même note de passage, avec une note estimée.","f4_h":"Apprenez les mots anglais","f4_p":"Les termes clés avec leur sens dans votre langue, et un petit quiz.","f5_h":"Écoutez les questions","f5_p":"Écoutez chaque question lue à voix haute en anglais.","f6_h":"Fonctionne hors ligne","f6_p":"Après votre première visite, étudiez partout, même sans internet.","how_h":"Comment ça marche","s1":"Choisissez votre langue et votre examen.","s2":"Lisez un court guide, puis entraînez-vous par sujet.","s3":"Passez un examen chronométré pour voir si vous êtes prêt.","langs_h":"Étudiez dans votre langue","langs_p":"Changez de langue à tout moment. L'anglais reste à côté de chaque question.","share_h":"Vous étudiez avec un ami ?","share_p":"Envoyez-lui un lien vers le même entraînement. C'est gratuit pour lui aussi.","share_btn":"Partager Paskle","share_home":"Entraînement gratuit aux examens CNA, d'aide à domicile et du permis du Massachusetts, en créole, français, espagnol, portugais et anglais :","share_exam":"Je m'entraîne pour l'examen {exam} avec Paskle. C'est gratuit, en créole, français, espagnol, portugais et anglais :","copied":"Lien copié. Collez-le dans un message à un ami.","indep":"Paskle est un outil d'étude indépendant, sans lien avec le RMV du Massachusetts, le département de la Santé publique ou un organisme d'examen. Le contenu provient de sources publiques gratuites, citées dans l'application.","privacy":"Confidentialité","terms":"Conditions","delete":"Supprimer le compte","contact":"Contact","ex_eyebrow":"Entraînement gratuit","ex_p":"{n} questions d'entraînement avec des guides d'étude, en créole, français, espagnol, portugais ou anglais, avec l'anglais à côté de chaque question.","ex_start":"Commencer l'entraînement {code}","ex_share":"Partager avec un ami","about_h":"À propos de l'examen","mock":"Examen d'entraînement Paskle : {n} questions en {min} minutes, {p} % pour réussir.","faq_line":"Et {n} réponses sur l'obtention du permis d'apprenti et du permis de conduire au Massachusetts.","inside_h":"Ce que vous allez étudier","other_h":"Autres examens","all_exams":"Tous les examens","pay.cna":"46 680 $ médiane","pay.lpn":"80 220 $ médiane","pay.rn":"104 550 $ médiane","pay.hha":"40 910 $ médiane","pay.truck":"63 030 $ médiane","cna.name":"Aide-soignant certifié (CNA)","cna.fact":"Examen écrit du MA : 60 questions, 60 minutes","cna.ch0":"Contrôle des infections","cna.ch1":"Votre rôle en maison de retraite","cna.ch2":"Santé mentale et démence","cna.ch3":"Maladies courantes","cna.ch4":"Contentions et alternatives","cna.ch5":"Mesurer et noter","cna.ch6":"Soins de fin de vie","cna.abbr":"CNA","hha.name":"Aide à domicile (HHA)","hha.fact":"14 sujets fédéraux (42 CFR 484.80) : écrit ou oral, plus des compétences observées par une infirmière (RN)","hha.ch0":"Votre rôle, vos limites et la communication","hha.ch1":"Observer, signaler et documenter","hha.ch2":"Température, pouls et respiration","hha.ch3":"Le contrôle des infections au domicile du client","hha.ch4":"Fonctions du corps et changements à signaler","hha.ch5":"Un domicile propre, sûr et sain","hha.ch6":"Reconnaître et gérer les urgences","hha.ch7":"Besoins et droits du client, protection contre la maltraitance","hha.ch8":"Hygiène personnelle et soins de présentation","hha.ch9":"Transferts et déplacements en sécurité","hha.ch10":"Amplitude des mouvements et positionnement","hha.ch11":"Nutrition et apport en liquides","hha.ch12":"Reconnaître et signaler les changements de la peau","hha.ch13":"Autres tâches, médicaments et maintien de la qualification","hha.abbr":"HHA","permit.name":"Permis d'apprenti conducteur du Massachusetts","permit.fact":"Examen du RMV : 25 questions, 18 pour réussir, disponible en créole haïtien","permit.ch0":"Votre permis d'apprenti, l'examen et la loi sur les conducteurs juniors","permit.ch1":"La sécurité d'abord","permit.ch2":"Partager la route","permit.ch3":"Infractions et suspensions","permit.ch4":"Alcool, drogues et conduite","permit.ch5":"Feux, panneaux et marquages au sol","permit.ch6":"Vitesse, voies, virages et priorité","permit.ch7":"Urgences, contrôles de police et accidents","permit.abbr":"permis","cdl.name":"Permis de conduire commercial (CDL)","cdl.fact":"Connaissances générales : 50 questions, 80 % pour réussir"},"es":{"lang_label":"Idioma","nav_exams":"Exámenes","nav_how":"Cómo funciona","nav_careers":"Carreras","nav_app":"App Android","lad_h":"¿A dónde puede llevarle su examen?","lad_p":"Cada examen puede ser el primer paso de una carrera. El pago es la mediana de Massachusetts (Bureau of Labor Statistics, mayo de 2025); abra un trabajo para ver sus fuentes.","home_car_p":"Vea 32 trabajos en Massachusetts: cuánto paga cada uno, qué requiere y a dónde puede llevarle. Cada página de trabajo muestra su camino, paso a paso.","lad_btn":"Explore los 32 trabajos en el mapa de carreras","lead_h":"A dónde puede llevarle este examen","lead_btn":"Ver todos los trabajos a los que puede llevarle","lad_cna":"CNA","lad_lpn":"LPN","lad_rn":"Enfermero registrado (RN)","lad_hha":"Auxiliar de salud en el hogar","lad_permit":"Permiso de aprendiz","lad_lic":"Licencia de conducir","lad_lic_n":"Licencia clase D","lad_permit_n":"Practique en Paskle","lad_truck":"Conductor de camión (CDL)","careers_h":"Planee su próximo paso","careers_p":"Vea a dónde puede llevarle ser CNA, asistente de salud en el hogar o tener licencia de conducir: empleos que pagan entre unos $80,000 y $110,000 al año en Massachusetts, y lo que pide cada uno.","careers_btn":"Ver el mapa de carreras","article_btn":"Leer: de CNA a LPN en Massachusetts","en_only":"Esta página está en inglés por ahora. La estamos traduciendo.","open_app":"Abrir la aplicación","hero_eyebrow":"CNA · Asistente de salud en el hogar · Permiso de Massachusetts","hero_h1":"Apruebe su examen en el idioma que mejor conoce.","hero_p":"Exámenes de práctica y guías de estudio gratis en criollo, francés, español, portugués e inglés. El inglés está al lado de cada pregunta, para que también aprenda las palabras del examen real.","cta_start":"Empezar a practicar gratis","cta_continue":"Seguir estudiando","play":"Disponible en Google Play","cta_android":"Obtener la aplicación Android","hero_note":"Sin registrarse · Funciona sin conexión · Sin anuncios","shot_alt":"Paskle en un teléfono","exams_h":"Elija su examen","q_count":"{n} preguntas de práctica","ch_count":"{n} capítulos","practice":"Practicar","details":"Detalles","share":"Compartir","soon":"Próximamente","features_h":"Cómo le ayuda Paskle","f1_h":"Guías de estudio claras","f1_p":"Capítulos cortos que enseñan lo que viene en el examen antes de practicar.","f2_h":"Cada respuesta explicada","f2_p":"Vea por qué una respuesta es correcta, con su fuente y página.","f3_h":"El formato del examen real","f3_p":"Exámenes cronometrados con la misma duración y nota para aprobar, y un puntaje estimado.","f4_h":"Aprenda las palabras en inglés","f4_p":"Términos clave con su significado en su idioma, y un breve cuestionario.","f5_h":"Escuche las preguntas","f5_p":"Escuche cada pregunta leída en voz alta en inglés.","f6_h":"Funciona sin conexión","f6_p":"Después de su primera visita, estudie donde sea, incluso sin internet.","how_h":"Cómo funciona","s1":"Elija su idioma y su examen.","s2":"Lea una guía corta y luego practique por tema.","s3":"Haga un examen cronometrado para ver si está listo.","langs_h":"Estudie en su idioma","langs_p":"Cambie de idioma cuando quiera. El inglés sigue al lado de cada pregunta.","share_h":"¿Estudia con un amigo?","share_p":"Envíele un enlace a la misma práctica. También es gratis para él.","share_btn":"Compartir Paskle","share_home":"Práctica gratis para los exámenes CNA, de asistente de salud en el hogar y del permiso de Massachusetts, en criollo, francés, español, portugués e inglés:","share_exam":"Estoy practicando para el examen {exam} con Paskle. Es gratis, en criollo, francés, español, portugués e inglés:","copied":"Enlace copiado. Péguelo en un mensaje a un amigo.","indep":"Paskle es una herramienta de estudio independiente, sin relación con el RMV de Massachusetts, el Departamento de Salud Pública ni ninguna empresa de exámenes. El contenido proviene de fuentes públicas gratuitas, citadas en la aplicación.","privacy":"Privacidad","terms":"Términos","delete":"Eliminar cuenta","contact":"Contacto","ex_eyebrow":"Práctica de examen gratis","ex_p":"{n} preguntas de práctica con guías de estudio, en criollo, francés, español, portugués o inglés, con el inglés al lado de cada pregunta.","ex_start":"Empezar la práctica de {code}","ex_share":"Compartir con un amigo","about_h":"Sobre el examen","mock":"Examen de práctica de Paskle: {n} preguntas en {min} minutos, {p}% para aprobar.","faq_line":"Además, {n} respuestas sobre cómo obtener su permiso y licencia en Massachusetts.","inside_h":"Lo que va a estudiar","other_h":"Otros exámenes","all_exams":"Todos los exámenes","pay.cna":"$46,680 mediana","pay.lpn":"$80,220 mediana","pay.rn":"$104,550 mediana","pay.hha":"$40,910 mediana","pay.truck":"$63,030 mediana","cna.name":"Asistente de enfermería certificado (CNA)","cna.fact":"Examen escrito de MA: 60 preguntas, 60 minutos","cna.ch0":"Control de infecciones","cna.ch1":"Su función en un hogar de ancianos","cna.ch2":"Salud mental y demencia","cna.ch3":"Enfermedades comunes","cna.ch4":"Sujeciones y alternativas","cna.ch5":"Medir y anotar","cna.ch6":"Cuidados al final de la vida","cna.abbr":"CNA","hha.name":"Auxiliar de salud en el hogar (HHA)","hha.fact":"14 temas federales (42 CFR 484.80): escrito u oral, más destrezas que observa una enfermera (RN)","hha.ch0":"Su función, sus límites y la comunicación","hha.ch1":"Observar, informar y documentar","hha.ch2":"Temperatura, pulso y respiración","hha.ch3":"Control de infecciones en el hogar del cliente","hha.ch4":"Funciones del cuerpo y cambios que debe informar","hha.ch5":"Un hogar limpio, seguro y saludable","hha.ch6":"Reconocer y manejar emergencias","hha.ch7":"Necesidades y derechos del cliente, y protección contra el abuso","hha.ch8":"Higiene personal y arreglo personal","hha.ch9":"Traslados y ambulación seguros","hha.ch10":"Rango de movimiento y posicionamiento","hha.ch11":"Nutrición e ingesta de líquidos","hha.ch12":"Reconocer e informar cambios en la piel","hha.ch13":"Otras tareas, medicamentos y mantenerse calificado","hha.abbr":"HHA","permit.name":"Permiso de aprendiz de Massachusetts","permit.fact":"Examen del RMV: 25 preguntas, 18 para aprobar, disponible en criollo haitiano","permit.ch0":"Su permiso de aprendiz, el examen y la ley de conductores menores","permit.ch1":"La seguridad primero","permit.ch2":"Compartir el camino","permit.ch3":"Infracciones y suspensiones","permit.ch4":"Alcohol, drogas y manejo","permit.ch5":"Semáforos, señales y marcas en el pavimento","permit.ch6":"Velocidad, carriles, giros y derecho de paso","permit.ch7":"Emergencias, paradas de la policía y choques","permit.abbr":"permiso","cdl.name":"Licencia de conducir comercial (CDL)","cdl.fact":"Conocimientos generales: 50 preguntas, 80% para aprobar"},"pt":{"lang_label":"Idioma","nav_exams":"Provas","nav_how":"Como funciona","nav_careers":"Carreiras","nav_app":"App Android","lad_h":"Aonde sua prova pode levar você?","lad_p":"Cada prova pode ser o primeiro degrau de uma carreira. O salário é a mediana de Massachusetts (Bureau of Labor Statistics, maio de 2025); abra uma profissão para ver as fontes.","home_car_p":"Veja 32 profissões em Massachusetts: quanto cada uma paga, o que exige e aonde pode levar. Cada página de profissão mostra seu caminho, passo a passo.","lad_btn":"Explore as 32 profissões no mapa de carreiras","lead_h":"Aonde esta prova pode levar você","lead_btn":"Ver todas as profissões a que ela pode levar","lad_cna":"CNA","lad_lpn":"LPN","lad_rn":"Enfermeiro registrado (RN)","lad_hha":"Auxiliar de saúde domiciliar","lad_permit":"Permissão de aprendiz","lad_lic":"Carteira de motorista","lad_lic_n":"Carteira classe D","lad_permit_n":"Pratique no Paskle","lad_truck":"Motorista de caminhão (CDL)","careers_h":"Planeje seu próximo passo","careers_p":"Veja aonde um CNA, um auxiliar de saúde domiciliar ou uma carteira de motorista podem levar você: empregos que pagam cerca de $80,000 a $110,000 por ano em Massachusetts, e o que cada um exige.","careers_btn":"Ver o mapa de carreiras","article_btn":"Leia: de CNA a LPN em Massachusetts","en_only":"Esta página está em inglês por enquanto. Estamos traduzindo.","open_app":"Abrir o aplicativo","hero_eyebrow":"CNA · Auxiliar de saúde domiciliar · Permissão de Massachusetts","hero_h1":"Passe na sua prova no idioma que você conhece melhor.","hero_p":"Simulados e guias de estudo gratuitos em crioulo haitiano, francês, espanhol, português e inglês. O inglês fica ao lado de cada pergunta, para você aprender também as palavras da prova real.","cta_start":"Comece a praticar grátis","cta_continue":"Continuar estudando","play":"Disponível no Google Play","cta_android":"Baixar o app para Android","hero_note":"Sem cadastro · Funciona offline · Sem anúncios","shot_alt":"Paskle em um celular","exams_h":"Escolha sua prova","q_count":"{n} perguntas de prática","ch_count":"{n} capítulos","practice":"Praticar","details":"Detalhes","share":"Compartilhar","soon":"Em breve","features_h":"Como o Paskle ajuda","f1_h":"Guias de estudo claros","f1_p":"Capítulos curtos que ensinam o que cai na prova antes de você praticar.","f2_h":"Cada resposta explicada","f2_p":"Veja por que uma resposta está certa, com a fonte e a página de onde ela vem.","f3_h":"O formato da prova real","f3_p":"Simulados cronometrados com o mesmo tamanho e a mesma nota para passar, mais uma nota estimada.","f4_h":"Aprenda as palavras em inglês","f4_p":"Termos-chave com o significado no seu idioma, e um quiz rápido de palavras.","f5_h":"Ouça as perguntas","f5_p":"Ouça cada pergunta lida em voz alta em inglês.","f6_h":"Funciona offline","f6_p":"Depois da primeira visita, estude em qualquer lugar, mesmo sem internet.","how_h":"Como funciona","s1":"Escolha seu idioma e sua prova.","s2":"Leia um guia curto e depois pratique por tema.","s3":"Faça um simulado cronometrado para ver se está pronto.","langs_h":"Estude no seu idioma","langs_p":"Troque de idioma quando quiser. O inglês continua ao lado de cada pergunta.","share_h":"Estudando com um amigo?","share_p":"Envie um link para a mesma prática. Também é grátis para ele.","share_btn":"Compartilhar o Paskle","share_home":"Prática grátis para as provas de CNA, auxiliar de saúde domiciliar e permissão de Massachusetts, em crioulo haitiano, francês, espanhol, português e inglês:","share_exam":"Estou praticando para a prova {exam} com o Paskle. É grátis, em crioulo haitiano, francês, espanhol, português e inglês:","copied":"Link copiado. Cole em uma mensagem para um amigo.","indep":"O Paskle é uma ferramenta de estudo independente. Não tem vínculo com o RMV de Massachusetts, o Departamento de Saúde Pública nem nenhuma empresa de provas. O conteúdo vem de fontes públicas gratuitas, citadas no aplicativo.","privacy":"Privacidade","terms":"Termos","delete":"Excluir conta","contact":"Contato","ex_eyebrow":"Prática grátis para a prova","ex_p":"{n} perguntas de prática com guias de estudo, em crioulo haitiano, francês, espanhol, português ou inglês, com o inglês ao lado de cada pergunta.","ex_start":"Começar a prática de {code}","ex_share":"Compartilhar com um amigo","about_h":"Sobre a prova","mock":"Simulado do Paskle: {n} perguntas em {min} minutos, {p}% para passar.","faq_line":"Mais {n} respostas sobre como tirar sua permissão e sua carteira em Massachusetts.","inside_h":"O que você vai estudar","other_h":"Outras provas","all_exams":"Todas as provas","pay.cna":"$46,680 mediana","pay.lpn":"$80,220 mediana","pay.rn":"$104,550 mediana","pay.hha":"$40,910 mediana","pay.truck":"$63,030 mediana","cna.name":"Auxiliar de Enfermagem Certificado (CNA)","cna.fact":"Prova escrita de MA: 60 perguntas, 60 minutos","cna.ch0":"Controle de infecções","cna.ch1":"Sua função em uma casa de repouso","cna.ch2":"Saúde mental e demência","cna.ch3":"Doenças comuns","cna.ch4":"Contenções e alternativas à contenção","cna.ch5":"Medir e registrar","cna.ch6":"Cuidados de fim de vida","cna.abbr":"CNA","hha.name":"Auxiliar de Saúde Domiciliar (HHA)","hha.fact":"14 temas federais (42 CFR 484.80): prova escrita ou oral, mais habilidades observadas por uma enfermeira (RN)","hha.ch0":"Sua função, seus limites e a comunicação","hha.ch1":"Observar, relatar e documentar","hha.ch2":"Temperatura, pulso e respiração","hha.ch3":"Controle de infecções na casa do cliente","hha.ch4":"Funções do corpo e mudanças a relatar","hha.ch5":"Uma casa limpa, segura e saudável","hha.ch6":"Reconhecer e lidar com emergências","hha.ch7":"Necessidades e direitos do cliente, proteção contra maus-tratos","hha.ch8":"Higiene pessoal e cuidados com a aparência","hha.ch9":"Transferência e deambulação seguras","hha.ch10":"Amplitude de movimento e posicionamento","hha.ch11":"Nutrição e ingestão de líquidos","hha.ch12":"Reconhecer e relatar mudanças na pele","hha.ch13":"Outras tarefas, medicamentos e manter a qualificação","hha.abbr":"HHA","permit.name":"Permissão de Aprendiz de Massachusetts","permit.fact":"Prova do RMV: 25 perguntas, 18 para passar, disponível em crioulo haitiano","permit.ch0":"Sua permissão de aprendiz, a prova e a lei do Motorista Júnior","permit.ch1":"Segurança em primeiro lugar","permit.ch2":"Compartilhar a via","permit.ch3":"Infrações e suspensões","permit.ch4":"Álcool, drogas e direção","permit.ch5":"Semáforos, placas e marcas no pavimento","permit.ch6":"Velocidade, faixas, conversões e preferência","permit.ch7":"Emergências, abordagens policiais e acidentes","permit.abbr":"permissão","cdl.name":"Carteira de Motorista Comercial (CDL)","cdl.fact":"Conhecimentos gerais: 50 perguntas, 80% para passar"}};
  var SITE = "https://paskleapp.com/";
  var TO_APP = { ht: "both", fr: "fr", es: "es", pt: "pt", en: "en" };          // website language -> app language mode
  var FROM_APP = { both: "ht", ht: "ht", fr: "fr", es: "es", pt: "pt", en: "en" };
  var app = {};
  try { app = JSON.parse(localStorage.getItem("pase:v1") || "{}") || {}; } catch (e) {}
  var q = new URLSearchParams(location.search);

  function pick() {
    var u = q.get("lang");
    if (u && FROM_APP[u]) return FROM_APP[u];                         // a shared link carries the sharer's language
    try { var s = localStorage.getItem("paskle:site-lang"); if (s && D[s]) return s; } catch (e) {}
    if (app.lang && FROM_APP[app.lang]) return FROM_APP[app.lang];      // someone who already uses the app
    var list = navigator.languages || [navigator.language || "en"];
    for (var i = 0; i < list.length; i++) {
      var b = String(list[i]).slice(0, 2).toLowerCase();
      if (D[b]) return b;
    }
    return "en";
  }
  var L = pick();

  function t(key, el) {
    var s = (D[L] && D[L][key]) || D.en[key];
    if (s == null) return null;
    return s.replace(/\{(\w+)\}/g, function (m, k) {
      if (k === "code" && el && el.dataset.code != null) { var p = document.body.dataset.page; return (D[L][p + ".abbr"] || el.dataset.code); }
      return el && el.dataset[k] != null ? el.dataset[k] : m;
    });
  }

  // Career pages carry their Kreyòl, French and Spanish text in <template data-lang="..."> next to the English <main>.
  var swap = document.querySelector("main[data-swap]");
  var swapEn = swap ? swap.innerHTML : "";

  function apply() {
    document.documentElement.lang = L;
    if (swap) {
      var tpl = document.querySelector('template[data-lang="' + L + '"]');
      var html = tpl ? tpl.innerHTML : swapEn;
      if (swap.dataset.lang !== (tpl ? L : "en")) { swap.innerHTML = html; swap.dataset.lang = tpl ? L : "en"; }
    }
    document.querySelectorAll("[data-t]").forEach(function (el) { var v = t(el.dataset.t, el); if (v != null) el.textContent = v; });
    document.querySelectorAll("[data-ta]").forEach(function (el) { var v = t(el.dataset.ta, el); if (v != null) el.alt = v; });
    document.querySelectorAll("a[data-app]").forEach(function (a) {
      var p = new URLSearchParams();
      if (a.dataset.app) p.set("exam", a.dataset.app);
      p.set("lang", TO_APP[L]);
      a.href = "/app?" + p.toString();
    });
    // People who already study with Paskle get "Continue studying" and go straight back to their exam.
    var cta = document.getElementById("cta");
    if (cta && app.track) { cta.textContent = t("cta_continue"); cta.href = "/app"; }
  
  var sel = document.getElementById("lang");
    if (sel) sel.value = L;
    // Pages that exist only in English for now say so to people reading the site in another language.
    document.querySelectorAll("[data-ennote]").forEach(function (el) { el.hidden = L === "en"; });
  }

  // Sources sit in a folded box; a citation link (or arriving with #src-3 in the address) opens it.
  function openSource(hash) {
    if (!hash || hash.indexOf("#src-") !== 0) return;
    var el = document.getElementById(hash.slice(1));
    var box = el && el.closest("details");
    if (box && !box.open) box.open = true;
    if (el) el.scrollIntoView({ block: "center" });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#src-"]');
    if (!a) return;
    e.preventDefault();
    var h = a.getAttribute("href");
    try { history.replaceState(null, "", h); } catch (err) {}
    openSource(h);
  });


  function toast(msg) {
    var el = document.getElementById("toast");
    if (!el) return;
    el.textContent = msg; el.classList.add("on");
    clearTimeout(toast.t); toast.t = setTimeout(function () { el.classList.remove("on"); }, 2600);
  }

  function share(exam) {
    var url = SITE + (exam || "") + (L !== "en" ? "?lang=" + TO_APP[L] : "");
    var name = exam ? t(exam + ".name") : "", code = exam ? D.en[exam + ".abbr"] : "";
    if (exam && exam !== "permit" && name.indexOf(code) < 0) name += " (" + code + ")";   // people know these exams by their letters
    var text = exam ? t("share_exam").replace("{exam}", name) : t("share_home");
    if (navigator.share) {
      navigator.share({ title: "Paskle", text: text, url: url }).catch(function () {});
      return;
    }
    var done = function () { toast(t("copied")); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text + " " + url).then(done, function () { window.prompt("", url); });
    else window.prompt("", url);
  }

  /* Anonymous daily counts, the same as in the app (content/COUNTS.md): totals only, no cookies or IDs,
     nothing counted when the browser asks not to be tracked. */
  var CFG = window.PASKLE_CONFIG || {}, SB = String(CFG.supabaseUrl || "").replace(/\/+$/, "");
  function count(ev, key) {
    try {
      if (!SB || navigator.doNotTrack === "1" || navigator.globalPrivacyControl === true) return;
      fetch(SB + "/rest/v1/rpc/count_event", { method: "POST", keepalive: true,
        headers: { "Content-Type": "application/json", apikey: CFG.supabaseKey },
        body: JSON.stringify({ p_event: ev, p_key: String(key || "").toLowerCase().slice(0, 32) }) }).catch(function () {});
    } catch (e) {}
  }
  function countOnce(ev, key) {
    try { var k = "pk.c." + ev + "." + (key || ""); if (sessionStorage.getItem(k)) return; sessionStorage.setItem(k, "1"); } catch (e) {}
    count(ev, key);
  }
  // Where a visit came from, as a rough label: a ?ref= tag you add to links, else the site that linked here.
  function source() {
    try {
      var tag = (q.get("ref") || q.get("utm_source") || "").toLowerCase().replace(/[^a-z0-9_.-]/g, "").slice(0, 24);
      if (tag) return "ref:" + tag;
      if (q.has("lang")) return "shared_link";
      var r = document.referrer ? new URL(document.referrer).hostname : "";
      if (!r) return "direct";
      if (/(^|\.)paskleapp\.com$/.test(r)) return "internal";
      var M = [["google", "google"], ["bing", "bing"], ["duckduckgo", "duckduckgo"], ["yahoo", "yahoo"], ["facebook", "facebook"], ["fb.", "facebook"],
        ["instagram", "instagram"], ["whatsapp", "whatsapp"], ["tiktok", "tiktok"], ["youtube", "youtube"], ["reddit", "reddit"], ["t.co", "x"],
        ["twitter", "x"], ["x.com", "x"], ["linkedin", "linkedin"], ["play.google", "play"], ["android-app", "android"]];
      for (var i = 0; i < M.length; i++) if (r.indexOf(M[i][0]) >= 0) return M[i][1];
      return "other";
    } catch (e) { return "other"; }
  }
  countOnce("visit", document.body.dataset.page);
  countOnce("source", source());

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-share]");
    if (b) { e.preventDefault(); count("share", b.dataset.share || "site"); share(b.dataset.share); return; }
    var a = e.target.closest("a[data-app]");
    if (a) { count("start", a.dataset.app || "home"); return; }
    if (e.target.closest("a[href*='play.google.com']")) count("play_click", document.body.dataset.page);
  });
  // Careers: job filters (/careers), the 3-question finder (/careers/start) and the map (/careers/map).
  // The page body is swapped when the language changes, so everything here uses delegation and re-reads the DOM.
  function fill(el, n, extra) {
    if (!el) return;
    var t = el.getAttribute("data-count") || "";
    el.textContent = t.replace("{n}", n).replace("{t}", extra && extra.t != null ? extra.t : "").replace("{start}", extra && extra.start || "");
  }
  // /careers: one state drives the doors, the filters, the map and the list, and survives a language switch.
  var CS = { pick: "", field: "", show: "all", view: "map", job: "", rest: false };
  (function () {
    var f = q.get("from"), g = q.get("field"), v = q.get("view"), j = q.get("job");
    if (/^(cna|hha|license|fresh)$/.test(f || "")) CS.pick = f;
    if (/^[a-z]+$/.test(g || "")) CS.field = g;
    if (v === "list") CS.view = "list";
    if (/^[a-z]+$/.test(j || "")) CS.job = j;
  })();
  function press(attr, v) {
    document.querySelectorAll("[" + attr + "]").forEach(function (b) {
      if (b.closest(".finder")) return;
      b.setAttribute("aria-pressed", b.getAttribute(attr) === v ? "true" : "false");
    });
  }
  function has(s, x) { return (" " + (s || "") + " ").indexOf(" " + x + " ") > -1; }
  function careersInit() {
    var ex = document.getElementById("explore");
    if (!ex || !ex.querySelector("[data-view-pane]")) return;
    press("data-pick", CS.pick); press("data-view", CS.view); press("data-field", CS.field); press("data-filter", CS.show);
    var fsel = ex.querySelector("[data-field-select]"), ssel = ex.querySelector("[data-filter-select]");
    if (fsel) fsel.value = CS.field; if (ssel) ssel.value = CS.show;
    var dirty = !!(CS.pick || CS.field || CS.show !== "all");
    ex.querySelectorAll(".subbar [data-clear]").forEach(function (b) { b.hidden = !dirty; });
    var v = CS.pick, n = 0, m = 0, shown = 0, total = 0;
    var mapPane = ex.querySelector('[data-view-pane="map"]'), listPane = ex.querySelector('[data-view-pane="list"]');
    mapPane.hidden = CS.view !== "map"; listPane.hidden = CS.view !== "list";
    listPane.classList.toggle("picked", !!v);
    ex.querySelectorAll(".startbox").forEach(function (sb) { sb.hidden = sb.dataset.start !== v; });
    function passes(el) {
      var d = el.dataset;
      return (!CS.field || d.group === CS.field) &&
             (CS.show === "all" || (CS.show === "practice" ? el.hasAttribute("data-practice") :
              CS.show === "nodegree" ? "ABC".indexOf(d.class) > -1 : d.kind === CS.show));
    }
    // The map: two columns that answer "where can this start lead?" (next steps, then jobs that need a new program);
    // every other job waits behind one button. With no start chosen: first jobs, then the $80k+ jobs.
    var cols = { a: [], b: [], rest: [] }, isMap = CS.view === "map";
    mapPane.querySelectorAll(".mnode").forEach(function (el) {
      var d = el.dataset, ok = passes(el), where;
      var hit = !!v && has(d.near, v), far = !!v && !hit && has(d.far, v);
      el.classList.toggle("focus", !!CS.job && d.key === CS.job);
      if (!v) where = d.kind === "dest" ? "b" : "a";
      else if (v === "fresh") where = hit ? (d.kind === "dest" ? "b" : "a") : "rest";
      else if (d.self === v) where = null;
      else where = hit ? "a" : far ? "b" : "rest";
      el.hidden = !ok || !where;
      if (where) cols[where].push(el);
      if (isMap) { total++; if (ok && where && where !== "rest") { shown++; if (hit) n++; if (far) m++; } }
    });
    function byPay(x, y) { return (+y.dataset.pay || 0) - (+x.dataset.pay || 0); }
    ["a", "b"].forEach(function (c) {
      var sec = mapPane.querySelector('[data-col="' + c + '"]'), ol = sec.querySelector("ol"), h = sec.querySelector(".colh");
      cols[c].sort(byPay).forEach(function (el) { ol.appendChild(el); });
      var mode = v && v !== "fresh" ? "data-h-pick" : "data-h", sub = sec.querySelector(".colsub");
      var cnt = cols[c].filter(function (el) { return !el.hidden; }).length;
      h.textContent = h.getAttribute(mode) + (v ? " (" + cnt + ")" : "");
      if (sub) sub.textContent = sub.getAttribute(mode);
      sec.hidden = !ol.querySelector(".mnode:not([hidden])");
    });
    var rb = mapPane.querySelector(".restbox"), rc = rb.querySelector(".restcol"), rbtn = rb.querySelector("[data-rest]");
    cols.rest.sort(byPay).forEach(function (el) { rc.appendChild(el); });
    var nRest = cols.rest.filter(function (el) { return !el.hidden; }).length;
    rb.hidden = !v || !nRest; rc.hidden = !CS.rest;
    rbtn.textContent = CS.rest ? rbtn.getAttribute("data-t-hide") : rbtn.getAttribute("data-t-show").replace("{n}", nRest);
    rbtn.setAttribute("aria-expanded", CS.rest ? "true" : "false");
    // The list: the jobs a chosen start leads to, marked solid (next step) or dashed (new program).
    listPane.querySelectorAll(".jobcard").forEach(function (el) {
      var d = el.dataset, ok = passes(el);
      var hit = !!v && has(d.near, v), far = !!v && !hit && has(d.far, v), self = !!v && d.self === v;
      if (v && !hit && !far && !self) ok = false;
      el.hidden = !ok;
      el.classList.toggle("hit", hit); el.classList.toggle("far", far); el.classList.toggle("self", self);
      el.classList.toggle("focus", !!CS.job && d.key === CS.job);
      if (!isMap) { total++; if (ok) { shown++; if (hit) n++; if (far) m++; } }
    });
    var out = ex.querySelector(".fcount"), names = {};
    try { names = JSON.parse(out.getAttribute("data-names") || "{}"); } catch (e) {}
    out.hidden = !!v && isMap;
    if (v === "fresh") out.textContent = (out.getAttribute("data-count-fresh") || "").replace("{n}", n);
    else if (v) out.textContent = (out.getAttribute("data-count-start") || "").replace("{start}", names[v] || v).replace("{n}", n).replace("{m}", m);
    else out.textContent = (out.getAttribute("data-count") || "").replace("{n}", shown).replace("{t}", total);
    ex.querySelector(".fnone").hidden = shown > 0;
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-pick],[data-view],[data-clear],[data-open-finder],[data-field],[data-filter],[data-rest]");
    if (!b || b.closest(".finder")) return;
    if (b.hasAttribute("data-open-finder")) { var fb = document.getElementById("finder"); if (fb) fb.open = true; return; }
    if (b.hasAttribute("data-rest")) CS.rest = !CS.rest;
    else if (b.hasAttribute("data-clear")) { CS.pick = ""; CS.field = ""; CS.show = "all"; CS.job = ""; CS.rest = false; }
    else if (b.hasAttribute("data-pick")) {
      // a second tap on the chosen start clears it
      CS.pick = b.getAttribute("aria-pressed") === "true" ? "" : b.dataset.pick; CS.field = ""; CS.show = "all"; CS.job = ""; CS.rest = false;
      count("map_pick", CS.pick || "all");
    } else if (b.hasAttribute("data-view")) { CS.view = b.dataset.view; count("careers_view", CS.view); }
    else if (b.hasAttribute("data-field")) CS.field = b.dataset.field;
    else if (b.hasAttribute("data-filter")) CS.show = b.dataset.filter;
    careersInit();
    if (b.classList.contains("door")) {
      var fc = document.querySelector("#explore .fcount");
      if (fc && fc.getBoundingClientRect().top > innerHeight * 0.8) fc.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  });
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.matches && t.matches("[data-field-select]")) { CS.field = t.value; careersInit(); return; }
    if (t.matches && t.matches("[data-filter-select]")) { CS.show = t.value; careersInit(); return; }
    var fm = e.target.closest && e.target.closest("[data-finder]");
    if (fm) fm.querySelector(".ferr").textContent = "";
  });
  document.addEventListener("submit", function (e) {
    var fm = e.target.closest("[data-finder]");
    if (!fm) return;
    e.preventDefault();
    var a = {};
    ["f1", "f2", "f3"].forEach(function (n) { var x = fm.querySelector("input[name=" + n + "]:checked"); a[n] = x ? x.value : ""; });
    var err = fm.querySelector(".ferr");
    if (!a.f1 || !a.f2 || !a.f3) { err.textContent = err.getAttribute("data-err"); return; }
    err.textContent = "";
    var groups = a.f1.split(" "), res = fm.parentNode.querySelector(".fitres"), list = res.querySelector(".fitlist");
    // A job shows if it's in the chosen field, or if it fits the timing and the reader's current start leads to it.
    // Their own job, and jobs that come before it (home health aide for a CNA), never show.
    var items = Array.prototype.slice.call(list.children).map(function (li) {
      var from = " " + li.dataset.from + " ", below = " " + li.dataset.below + " ";
      var g = groups.indexOf(li.dataset.group) > -1, t = li.dataset.kind === a.f2;
      var r = a.f3 !== "none" && from.indexOf(" " + a.f3 + " ") > -1;
      var s = (g ? 4 : 0) + (t ? 2 : 0) + (r ? 1 : 0);
      if (!g && !(t && r)) s = 0;
      if (li.dataset.key === a.f3 || below.indexOf(" " + a.f3 + " ") > -1) s = 0;
      return { li: li, s: s, pay: +li.dataset.pay };
    });
    items.sort(function (x, y) { return y.s - x.s || y.pay - x.pay; });
    items.forEach(function (it, i) { it.li.hidden = i > 2 || it.s <= 0; list.appendChild(it.li); });
    res.querySelector(".fithead").hidden = false;
    res.querySelector(".fitnote").hidden = false;
    count("finder", a.f1.split(" ")[0] + "/" + a.f2 + "/" + a.f3);
    res.querySelector(".fithead").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  });
  var sel = document.getElementById("lang");
  if (sel) sel.addEventListener("change", function () {
    L = sel.value;
    try { localStorage.setItem("paskle:site-lang", L); } catch (e) {}
    apply();
    careersInit();
  });
  apply();
  careersInit();
  openSource(location.hash);
  if (CS.job) {
    var fj = document.querySelector('[data-view-pane="map"] .mnode.focus');
    if (fj) setTimeout(function () { fj.scrollIntoView({ block: "center" }); }, 60);
  }
  // Clean the address after reading a shared link's language.
  if (q.has("lang")) { q.delete("lang"); try { history.replaceState(null, "", location.pathname + (q.toString() ? "?" + q : "") + location.hash); } catch (e) {} }

})();
