import os, json, html
ROOT='/Users/inaki/etc-reclamaciones'
BASE='https://recupera.equilibratucamino.com'
DATE='2026-12-19'
WA='34611847645'

A=[
{
'slug':'chargeback-casino-que-es-y-como-funciona',
'title':'Chargeback en casinos online: qué es y cómo funciona',
'h1':'Chargeback en casinos online: qué es y cómo funciona',
'desc':'Qué es el chargeback, cómo funciona con tarjetas Visa y Mastercard y cuándo puedes reclamar depósitos hechos en un casino online sin licencia en España.',
'lead':'Si has depositado dinero con tarjeta en un casino online sin licencia, puedes reclamar a tu banco la devolución de esos cargos. Esa reclamación se llama chargeback.',
'body':[
('¿Qué es un chargeback?','<p>Un chargeback (o contracargo) es la reclamación que el titular de una tarjeta presenta ante su banco para disputar un cargo. El banco revisa la operación con la red de la tarjeta (Visa o Mastercard) y, si procede, el importe puede devolverse a la cuenta del cliente.</p><p>Es un mecanismo pensado para proteger a quien paga con tarjeta cuando un cobro es irregular, no reconocido o no se corresponde con lo contratado.</p>'),
('¿Cuándo se puede reclamar un chargeback a un casino?','<p>Cada caso es distinto, pero estos son los escenarios más habituales en los que tiene sentido estudiar una reclamación:</p><ul><li>El casino <strong>no tiene licencia de la Dirección General de Ordenación del Juego (DGOJ)</strong> para operar en España.</li><li>Los cargos aparecen en tu extracto con <strong>nombres de comercios que no son el casino</strong> (tiendas digitales, servicios tecnológicos, pasarelas).</li><li>Te han <strong>bloqueado retiradas o el acceso</strong> a tu cuenta.</li><li>Has jugado desde España en una plataforma que no aplica los controles obligatorios, como el Registro General de Interdicciones de Acceso al Juego (RGIAJ).</li></ul>'),
('¿Cómo funciona paso a paso?','<ol><li><strong>Reúne los cargos.</strong> Descarga tus extractos bancarios en PDF y localiza cada depósito.</li><li><strong>Identifica los comercios.</strong> Los pagos a casinos sin licencia suelen aparecer bajo otros nombres.</li><li><strong>Prepara el expediente.</strong> Fechas, importes y comunicaciones con el casino.</li><li><strong>Presenta la reclamación a tu banco</strong> como titular de la tarjeta.</li><li><strong>Seguimiento.</strong> El banco responde según los plazos de la red de tarjetas.</li></ol><p>En ETC estudiamos tu caso gratis, preparamos la documentación técnica y te guiamos en cada paso.</p>'),
('¿Puedo garantizar que recuperaré el dinero?','<p>Ningún despacho serio puede garantizarlo de antemano: la decisión final la toma el banco. Lo que sí se puede hacer es revisar si tus cargos cumplen los requisitos y presentar la reclamación con la documentación correcta.</p>'),
],
'faq':[('¿Qué es un chargeback en un casino online?','Es la reclamación que haces a tu banco para disputar cargos de tarjeta realizados en un casino online. El banco la revisa con Visa o Mastercard y, si procede, puede devolverte el importe.'),
('¿Se puede hacer chargeback en un casino sin licencia?','Sí, puedes reclamar. Que el casino no tenga licencia DGOJ es uno de los puntos que se estudian. Cada caso se analiza por separado y no se puede garantizar el resultado.'),
('¿Cuánto cuesta el estudio de mi caso?','El estudio es gratuito y sin pagos por adelantado. Solo pagas si se recupera tu dinero.')],
},
{
'slug':'plazo-chargeback-casino-120-dias',
'title':'Plazo para reclamar el dinero de un casino: 120 días y 13 meses',
'h1':'Plazo para reclamar el dinero de un casino con tarjeta',
'desc':'Cuánto tiempo tienes para reclamar depósitos de casino con tarjeta: el plazo de 120 días de Visa y Mastercard y el margen de 13 meses de PSD2.',
'lead':'Reclamar a tiempo es clave. Con tarjeta Visa o Mastercard, el plazo habitual del chargeback es de unos 120 días desde el cargo, aunque en algunos casos hay más margen.',
'body':[
('El plazo de 120 días','<p>Las redes Visa y Mastercard fijan, de forma general, un plazo de <strong>120 días</strong> para iniciar un chargeback desde la fecha del cargo. Pasado ese tiempo, la reclamación por esta vía suele ser más difícil.</p><p>Por eso, si has jugado en un casino sin licencia en los últimos cuatro meses, conviene revisar tu caso cuanto antes.</p>'),
('El margen de hasta 13 meses (PSD2)','<p>La normativa europea de servicios de pago (PSD2) contempla en determinados supuestos un plazo mayor, de hasta <strong>13 meses</strong>, para comunicar operaciones de pago no autorizadas o incorrectas. Que sea aplicable depende de las circunstancias de cada operación.</p>'),
('¿Y si ya han pasado más de 120 días?','<p>Aunque haya pasado el plazo general, déjanos tus datos igualmente: en algunos casos hay más margen y lo revisamos individualmente. No descartes tu caso por tu cuenta.</p>'),
('Qué hacer hoy mismo','<ul><li>Descarga tus extractos bancarios en PDF.</li><li>Subraya los cargos a casinos (aunque salgan con otro nombre).</li><li>Anota la fecha del primer y del último depósito.</li><li>No borres emails ni chats con el casino.</li></ul>'),
],
'faq':[('¿Cuántos días tengo para reclamar un cargo de casino con tarjeta?','De forma general, unos 120 días desde la fecha del cargo en Visa y Mastercard. En algunos casos hay más margen.'),
('¿Qué es el plazo de 13 meses?','Es el margen que contempla la normativa europea PSD2 para comunicar determinadas operaciones de pago no autorizadas o incorrectas. Depende de cada caso.'),
('¿Puedo reclamar si pasaron más de 4 meses?','Puedes consultarlo: en algunos casos hay más margen. Lo revisamos sin compromiso.')],
},
{
'slug':'casinos-sin-licencia-espana-como-reconocerlos',
'title':'Casinos sin licencia en España: cómo reconocerlos',
'h1':'Casinos online sin licencia en España: cómo reconocerlos',
'desc':'Cómo saber si un casino online tiene licencia de la DGOJ en España, qué señales delatan a un casino sin licencia y qué puedes hacer si has depositado dinero.',
'lead':'Para ofrecer juego online en España hace falta licencia de la Dirección General de Ordenación del Juego (DGOJ). Muchas plataformas extranjeras operan sin ella.',
'body':[
('¿Qué es la DGOJ?','<p>La DGOJ es el organismo que regula el juego online en España. Un operador autorizado debe figurar en su listado oficial de licencias y aplicar controles como la verificación de identidad y el Registro General de Interdicciones de Acceso al Juego (RGIAJ).</p>'),
('Señales de un casino sin licencia','<ul><li>No aparece en el <strong>listado oficial de operadores</strong> de la DGOJ.</li><li>Acepta jugadores desde España pero tiene <strong>licencia de otro país</strong> (por ejemplo, Curazao) o ninguna.</li><li>No pide verificación de identidad estricta ni consulta el RGIAJ.</li><li>Los cargos en tu tarjeta aparecen con <strong>nombres de tiendas o servicios digitales</strong>.</li><li>Pone obstáculos para <strong>retirar</strong> tus ganancias o bloquea la cuenta.</li></ul>'),
('Qué hacer si ya has depositado','<p>Si has depositado con tarjeta Visa o Mastercard, puedes reclamar la devolución mediante chargeback. Reúne tus extractos y cuéntanos en qué casinos jugaste: estudiamos tu caso de forma gratuita.</p>'),
('Casinos que revisamos con frecuencia','<p>Analizamos casos de plataformas como MyStake, VeloBet, Rolletto, Spinanga, Wazamba, Nomini o 22Bet, entre otras. Si el tuyo no está en la lista, igualmente puedes consultarlo.</p>'),
],
'faq':[('¿Cómo sé si un casino tiene licencia en España?','Comprueba que figura en el listado oficial de operadores con licencia de la DGOJ. Si no aparece, no está autorizado para operar en España.'),
('¿Es ilegal jugar en un casino sin licencia?','El riesgo recae sobre todo en el operador, pero el jugador pierde las garantías y protecciones del juego regulado. Si has depositado, puedes estudiar una reclamación.'),
('¿Puedo recuperar dinero de un casino sin licencia?','Puedes reclamar la devolución de depósitos hechos con tarjeta mediante chargeback. No se puede garantizar el resultado, pero el estudio es gratuito.')],
},
{
'slug':'como-reclamar-deposito-casino-tarjeta-visa-mastercard',
'title':'Cómo reclamar un depósito de casino con tarjeta Visa o Mastercard',
'h1':'Cómo reclamar un depósito de casino con tarjeta Visa o Mastercard',
'desc':'Guía práctica para reclamar a tu banco depósitos hechos en un casino online con tarjeta Visa o Mastercard: documentos, pasos y plazos.',
'lead':'Si pagaste a un casino online con tarjeta, tu banco es quien tramita la reclamación. Esto es lo que necesitas preparar y cómo evitar errores.',
'body':[
('Documentos que necesitas','<ul><li><strong>Extractos bancarios en PDF</strong> de los meses en que depositaste.</li><li>Capturas o emails del casino (confirmaciones, bloqueos de retirada).</li><li>Tu identificación como titular de la tarjeta.</li><li>La lista de casinos y los importes aproximados.</li></ul>'),
('Pasos para reclamar','<ol><li>Localiza cada cargo y su fecha en el extracto.</li><li>Comprueba que estás dentro de plazo (unos 120 días en general).</li><li>Prepara un resumen ordenado de cargos, fechas e importes.</li><li>Presenta la reclamación a tu banco como titular.</li><li>Haz seguimiento de la respuesta.</li></ol>'),
('Errores frecuentes','<ul><li>Esperar demasiado y perder el plazo.</li><li>Reclamar solo una parte de los cargos.</li><li>No identificar los pagos que aparecen con otro nombre comercial.</li><li>Borrar la comunicación con el casino.</li></ul>'),
('Cómo te ayudamos en ETC','<p>Estudiamos tu caso gratis, preparamos la documentación técnica y te guiamos paso a paso. La reclamación la presentas tú como titular de la tarjeta. Solo pagas si se recupera tu dinero.</p>'),
],
'faq':[('¿Quién presenta la reclamación al banco?','La presentas tú, como titular de la cuenta o de la tarjeta. Nosotros preparamos la documentación y te guiamos.'),
('¿Qué documentos necesito para reclamar?','Normalmente tus extractos bancarios y cualquier comunicación con el casino.'),
('¿Cuánto tarda una reclamación?','Depende del caso y de la entidad. Te mantenemos informado en cada fase.')],
},
{
'slug':'casino-bloquea-retirada-que-hacer',
'title':'Mi casino online me bloquea la retirada: qué puedo hacer',
'h1':'Mi casino online me bloquea la retirada: qué puedo hacer',
'desc':'Qué hacer si un casino online te bloquea la retirada de dinero o cierra tu cuenta: pasos, documentos y cómo estudiar una reclamación con tu tarjeta.',
'lead':'Que un casino bloquee tu retirada o cierre tu cuenta tras pedirte más documentación es una situación muy habitual en plataformas sin licencia. Puedes actuar.',
'body':[
('Por qué ocurre','<p>Los casinos sin licencia en España no están sujetos a la supervisión de la DGOJ. Algunos alegan «verificaciones» interminables, supuestas infracciones de condiciones o simplemente dejan de responder cuando intentas retirar.</p>'),
('Qué hacer primero','<ul><li><strong>Guarda todo</strong>: emails, chats, capturas del saldo y de la solicitud de retirada.</li><li><strong>No hagas más depósitos</strong> para «desbloquear» la cuenta.</li><li>Descarga tus <strong>extractos bancarios</strong> con los cargos al casino.</li><li>Anota fechas e importes de depósitos y de la retirada solicitada.</li></ul>'),
('Reclamar con tu tarjeta','<p>Si depositaste con tarjeta Visa o Mastercard, puedes estudiar una reclamación de los depósitos mediante chargeback. Cuanto antes, mejor, porque existen plazos (unos 120 días en general).</p>'),
('Cuéntanos tu caso','<p>Déjanos tus datos y estudiamos tu caso de forma gratuita. No podemos garantizar el resultado, pero revisamos si tus cargos pueden reclamarse.</p>'),
],
'faq':[('¿Qué hago si un casino no me deja retirar mi dinero?','Guarda toda la comunicación, no hagas más depósitos y reúne tus extractos. Después puedes estudiar una reclamación de los depósitos hechos con tarjeta.'),
('¿Puedo recuperar los depósitos si me han bloqueado la cuenta?','Puedes reclamar. Que te bloqueen retiradas o la cuenta es una circunstancia que se tiene en cuenta al estudiar el caso.'),
('¿Hay que pagar por adelantado?','No. El estudio es gratuito y solo pagas si se recupera tu dinero.')],
},

{
'slug':'rgiaj-autoprohibicion-casino-online-que-hacer',
'title':'RGIAJ y autoprohibición: qué hacer si un casino te dejó jugar',
'h1':'RGIAJ y autoprohibición: qué hacer si un casino online te dejó jugar',
'desc':'Qué es el RGIAJ, cómo funciona la autoprohibición del juego en España y qué puedes hacer si un casino sin licencia te permitió jugar estando inscrito.',
'lead':'El Registro General de Interdicciones de Acceso al Juego (RGIAJ) existe para que quien lo pide no pueda jugar. Los operadores sin licencia en España no lo consultan.',
'body':[
('¿Qué es el RGIAJ?','<p>Es el registro oficial en el que se inscriben las personas que solicitan no poder acceder a juegos de azar, o a quienes una resolución judicial se lo prohíbe. Los operadores con licencia de la DGOJ están obligados a consultarlo y a impedir el acceso.</p>'),
('Casinos sin licencia y RGIAJ','<p>Los casinos que operan en España sin licencia no están sujetos a esa obligación y no aplican este control. Si estabas inscrito y aun así pudiste registrarte y depositar, es un dato relevante para estudiar tu caso.</p>'),
('Qué puedes hacer','<ul><li>Guarda la <strong>prueba de tu inscripción</strong> en el RGIAJ si la tienes.</li><li>Reúne los <strong>extractos bancarios</strong> con los depósitos al casino.</li><li>Anota las <strong>fechas</strong> de los depósitos posteriores a tu inscripción.</li><li>Pide ayuda profesional si el juego se te ha ido de las manos.</li></ul>'),
('Reclamar los depósitos','<p>Si pagaste con tarjeta Visa o Mastercard, puedes estudiar una reclamación de esos depósitos mediante chargeback. Cuéntanos tu caso: el estudio es gratuito y no garantizamos resultados.</p>'),
],
'faq':[('¿Qué es el RGIAJ?','Es el Registro General de Interdicciones de Acceso al Juego: el listado de personas que no pueden acceder a juegos de azar en España.'),
('¿Los casinos sin licencia consultan el RGIAJ?','No están obligados a hacerlo, porque no operan bajo la supervisión de la DGOJ.'),
('¿Puedo reclamar si estaba inscrito y jugué igualmente?','Puedes consultarlo. Es un dato importante al estudiar el caso, aunque no se puede garantizar el resultado.')],
},
{
'slug':'cargos-casino-extracto-bancario-otro-nombre',
'title':'Cargos de casino en tu extracto con otro nombre: cómo identificarlos',
'h1':'Cargos de casino que aparecen con otro nombre en tu extracto',
'desc':'Por qué los pagos a casinos sin licencia aparecen en el banco como tiendas o servicios digitales y cómo identificarlos para reclamar tus depósitos.',
'lead':'Muchos casinos sin licencia no cobran con su nombre. En tu extracto el cargo puede aparecer como una tienda online o un servicio tecnológico.',
'body':[
('Por qué aparecen con otro nombre','<p>Los casinos extranjeros suelen usar pasarelas y comercios intermediarios para cobrar con tarjeta. Por eso el concepto del cargo no menciona el casino y puede parecer una compra cualquiera.</p>'),
('Cómo reconocerlos','<ul><li>Conceptos genéricos: <strong>tienda digital, servicios tecnológicos, pagos online</strong>.</li><li>Comercios con <strong>nombres que no conoces</strong> y que coinciden en fecha con tus depósitos.</li><li>Importes <strong>redondos y repetidos</strong> (por ejemplo, 20, 50 o 100 euros).</li><li>Cargos de <strong>países distintos</strong> al del casino.</li></ul>'),
('Cómo localizarlos paso a paso','<ol><li>Descarga el extracto en PDF de los últimos meses.</li><li>Cruza las fechas con las de tus depósitos en el casino.</li><li>Marca todos los cargos sospechosos.</li><li>Guárdalos todos juntos para reclamar.</li></ol>'),
('Te ayudamos a revisarlos','<p>En ETC analizamos cada cargo de tu extracto para ver cuáles pueden reclamarse. El estudio es gratuito y solo pagas si se recupera tu dinero.</p>'),
],
'faq':[('¿Por qué mi banco no muestra el nombre del casino?','Porque los cobros se canalizan por comercios intermediarios con otros nombres comerciales.'),
('¿Puedo reclamar si el cargo no pone casino?','Sí, puedes. Lo importante es poder relacionar el cargo con tus depósitos en el casino.'),
('¿Cómo sé qué cargos son del casino?','Compara fechas e importes con los de tu cuenta de jugador y revisa conceptos genéricos de tienda o servicios digitales.')],
},
{
'slug':'casino-con-licencia-dgoj-vs-sin-licencia-diferencias',
'title':'Casino con licencia DGOJ vs. sin licencia: diferencias',
'h1':'Casino con licencia DGOJ o sin licencia: qué cambia para ti',
'desc':'Diferencias entre un casino online con licencia de la DGOJ y uno sin licencia en España: garantías, controles, retiradas y qué puedes reclamar.',
'lead':'Jugar en un operador con licencia española no es lo mismo que hacerlo en uno extranjero sin autorización. Estas son las diferencias que importan.',
'body':[
('Con licencia DGOJ','<ul><li>Aparece en el <strong>listado oficial</strong> de operadores autorizados.</li><li>Verifica tu identidad y <strong>consulta el RGIAJ</strong>.</li><li>Debe ofrecer herramientas de <strong>juego seguro</strong> y límites de depósito.</li><li>Está sujeto a la <strong>supervisión</strong> de la administración española.</li></ul>'),
('Sin licencia','<ul><li>No figura en el listado de la DGOJ.</li><li>Suele tener <strong>otra licencia extranjera</strong> o ninguna.</li><li>No aplica los controles obligatorios en España.</li><li>Si hay un problema (retiradas bloqueadas, cierre de cuenta), <strong>no tienes la protección del juego regulado</strong>.</li></ul>'),
('¿Y si ya depositaste en uno sin licencia?','<p>Si pagaste con tarjeta Visa o Mastercard, puedes estudiar una reclamación de los depósitos mediante chargeback. Cuanto antes, mejor: hay plazos de unos 120 días en general.</p>'),
('Estudia tu caso gratis','<p>Cuéntanos en qué casinos jugaste y cuánto depositaste. Revisamos si se puede reclamar. No podemos garantizar el resultado.</p>'),
],
'faq':[('¿Cómo compruebo si un casino tiene licencia en España?','Busca su nombre en el listado oficial de operadores autorizados de la DGOJ.'),
('¿Qué riesgos tiene jugar en un casino sin licencia?','No aplica los controles obligatorios y, si surgen problemas, no cuentas con las garantías del juego regulado.'),
('¿Puedo reclamar un depósito en un casino sin licencia?','Puedes reclamar depósitos hechos con tarjeta mediante chargeback. El resultado no está garantizado.')],
},
{
'slug':'cuanto-cuesta-reclamar-dinero-casino-solo-pagas-si-recuperas',
'title':'Cuánto cuesta reclamar el dinero de un casino: solo pagas si recuperas',
'h1':'Cuánto cuesta reclamar el dinero de un casino sin licencia',
'desc':'Cómo funciona el pago en una reclamación de depósitos de casino: estudio gratuito, sin pagos por adelantado y solo pagas si se recupera tu dinero.',
'lead':'Antes de reclamar, lo normal es preguntarse cuánto cuesta. En ETC el estudio de tu caso es gratuito y no pagas nada por adelantado.',
'body':[
('El estudio es gratuito','<p>Revisamos tu caso sin coste y sin compromiso. Te decimos si hay opciones de reclamar tus depósitos antes de que tengas que decidir nada.</p>'),
('Cuándo se paga','<p>Solo si recuperas tu dinero: el 25% más IVA de lo recuperado, en las 48 horas siguientes a que el banco te lo devuelva. Fuera de España el IVA normalmente no aplica.</p>'),
('Qué incluye','<ul><li>Análisis de tus cargos y del plazo.</li><li>Preparación de la documentación técnica.</li><li>Guía paso a paso para presentar la reclamación a tu banco.</li><li>Seguimiento hasta la respuesta.</li></ul>'),
('Sin garantías falsas','<p>No podemos garantizar el resultado de antemano: la decisión final es del banco. Por eso no hay pagos por adelantado.</p>'),
],
'faq':[('¿Cuánto cuesta el estudio del caso?','Nada. Es gratuito y sin pagos por adelantado.'),
('¿Cuándo se paga?','Solo si recuperas tu dinero: el 25% más IVA de lo recuperado, en las 48 horas siguientes a que el banco te lo devuelva.'),
('¿Qué pasa si no se recupera nada?','Si no se recupera tu dinero, no pagas.')],
},
{
'slug':'reclamar-dinero-casino-latinoamerica-tarjeta',
'title':'Reclamar dinero de un casino online desde Latinoamérica',
'h1':'Reclamar dinero de un casino online desde Latinoamérica',
'desc':'Si pagaste con tarjeta Visa o Mastercard en un casino online desde Latinoamérica, puedes estudiar una reclamación de tus depósitos. Así funciona.',
'lead':'No hace falta vivir en España para estudiar una reclamación. Si el pago se hizo con tarjeta Visa o Mastercard, analizamos tu caso.',
'body':[
('Qué casos estudiamos','<p>Estudiamos casos de Latinoamérica cuando los depósitos se hicieron con tarjeta Visa o Mastercard en un casino online. Cada país y cada banco tienen sus particularidades, por eso revisamos cada caso de forma individual.</p>'),
('Qué necesitas','<ul><li>Extractos de tu tarjeta con los cargos al casino.</li><li>Fechas e importes de los depósitos.</li><li>Capturas o emails del casino, si los tienes.</li></ul>'),
('Plazos','<p>Existen plazos para reclamar (unos 120 días en las normas de Visa y Mastercard en general), por lo que conviene no esperar. Si ya pasaron, consúltanos igualmente.</p>'),
('Cómo empezar','<p>Déjanos tus datos y el casino donde jugaste. Estudiamos tu caso gratis y sin compromiso. Solo pagas si se recupera tu dinero. No garantizamos el resultado.</p>'),
],
'faq':[('¿Puedo reclamar desde Latinoamérica?','Estudiamos casos de Latinoamérica cuando el pago se hizo con tarjeta Visa o Mastercard.'),
('¿Qué documentos necesito?','Los extractos de la tarjeta con los cargos al casino y las fechas e importes de los depósitos.'),
('¿Cuánto cuesta?','El estudio es gratuito y solo pagas si se recupera tu dinero.')],
},
{
'slug':'polymarket-kalshi-espana-bloqueo-consumo-que-significa',
'title':'Polymarket y Kalshi en España: bloqueo de Consumo y qué significa para ti',
'h1':'Polymarket y Kalshi en España: bloqueo de Consumo y qué significa para ti',
'desc':'El Ministerio de Consumo ordenó el bloqueo cautelar de Polymarket y Kalshi por operar sin habilitación. Qué son, qué riesgos tienen y qué puedes hacer si perdiste dinero.',
'lead':'Polymarket y Kalshi se presentan como mercados de predicción, pero en la práctica permiten apostar sobre casi cualquier suceso. Consumo ha ordenado su bloqueo cautelar en España.',
'body':[
('Qué son Polymarket y Kalshi','<p>Son plataformas de «mercados de predicción»: el usuario compra acciones sobre el resultado de un suceso futuro (unas elecciones, un partido, una decisión política) y el precio refleja la probabilidad que el mercado le da. Si aciertas, cobras; si fallas, pierdes lo apostado.</p><p>Aunque se venden como una herramienta de información, el mecanismo es el de una apuesta. Así lo planteamos desde ETC en la entrevista que nos hizo <a href="https://www.publico.es/sociedad/ataque-nuclear-israel-nueva-pandemia-apuestas-insolitas-nuevo-casino-global.html" target="_blank" rel="noopener">Diario Público</a>: al presentarse como «predicciones», el usuario cree que es menos peligroso, pero la ludopatía sigue presente.</p>'),
('Qué ha hecho el Ministerio de Consumo','<p>Según publicó Público, el Ministerio de Consumo abrió un expediente sancionador y ordenó el bloqueo cautelar de ambas plataformas por vulnerar la normativa de juego, ya que estarían operando sin la habilitación administrativa que exige la ley en España.</p><p>En la práctica, operar juego online en España requiere licencia de la DGOJ. Si una plataforma no la tiene, no está autorizada a ofrecer sus servicios en nuestro país. Puedes ver cómo distinguirlas en nuestra guía sobre <a href="/articulos/casinos-sin-licencia-espana-como-reconocerlos/">casinos sin licencia en España</a>.</p>'),
('Los riesgos que señalan los expertos','<ul><li><strong>Muy pocos ganan.</strong> Un estudio de la Universidad de Toronto citado por Público indica que menos del 1% de los usuarios se lleva más del 75% del dinero que circula.</li><li><strong>Problemas con los cobros.</strong> Hay usuarios que denuncian en foros que no han recibido sus ganancias.</li><li><strong>Información privilegiada.</strong> Quien conoce de antemano una decisión sensible tiene ventaja sobre el resto.</li><li><strong>Riesgo de adicción.</strong> Es el mismo patrón que en otras apuestas, con una imagen más «seria».</li></ul>'),
('Usar VPN no te protege','<p>Hay quien accede desde otros países con una VPN para saltarse las restricciones. Eso no hace la plataforma legal en España y te deja con menos garantías si algo sale mal: sin licencia no hay un regulador al que acudir ni mecanismos de protección del jugador, como el <a href="/articulos/rgiaj-autoprohibicion-casino-online-que-hacer/">registro de autoprohibidos (RGIAJ)</a>.</p>'),
('Si perdiste dinero, qué puedes hacer','<p>Estudiamos cada caso de forma individual. Si pagaste con tarjeta Visa o Mastercard, puede existir una vía de reclamación a través del banco (<a href="/articulos/chargeback-casino-que-es-y-como-funciona/">chargeback</a>), con <a href="/articulos/plazo-chargeback-casino-120-dias/">plazos</a> que conviene no dejar pasar. Si los depósitos se hicieron en criptomonedas, el chargeback normalmente no es aplicable y habría que valorar otras opciones.</p><p>Puedes reclamar, pero no podemos garantizar el resultado. El estudio de tu caso es gratuito y solo pagas si se recupera tu dinero.</p>'),
('Si sientes que has perdido el control','<p>Si apostar ya te genera ansiedad o no puedes parar, pedir ayuda a tiempo marca la diferencia. En Equilibra tu Camino acompañamos a personas con problemas de juego, además de estudiar su reclamación.</p>'),
],
'faq':[('¿Son legales Polymarket y Kalshi en España?','Según informó Público, el Ministerio de Consumo ordenó el bloqueo cautelar de ambas y abrió un expediente sancionador por operar sin la habilitación administrativa exigida.'),
('¿Qué son los mercados de predicción?','Plataformas donde se compran acciones sobre el resultado de sucesos futuros. En la práctica funcionan como apuestas.'),
('¿Puedo reclamar si perdí dinero en Polymarket?','Depende de cómo pagaste. Con tarjeta Visa o Mastercard puede existir una vía de reclamación; con criptomonedas el chargeback normalmente no aplica. Estudiamos cada caso, sin garantizar el resultado.'),
('¿Cuánto cuesta el estudio?','El estudio es gratuito y solo pagas si se recupera tu dinero.')],
},
{
'slug':'casino-sin-licencia-espana-guia-completa',
'title':'Casino sin licencia en España: guía completa y qué hacer si has perdido dinero',
'h1':'Casino sin licencia en España: guía completa y qué hacer si has perdido dinero',
'desc':'Qué es un casino sin licencia en España, cómo reconocerlo, qué riesgos tiene y qué puedes hacer si depositaste con tarjeta: chargeback, plazos y pasos.',
'lead':'Si has jugado en un casino online sin licencia de la DGOJ, no estás solo y puedes tener opciones. Esta guía reúne lo esencial: cómo reconocerlos, por qué son un riesgo y cómo reclamar tus depósitos.',
'body':[
('Qué es un casino sin licencia','<p>En España, para ofrecer juego online hace falta una licencia de la Dirección General de Ordenación del Juego (DGOJ). Un casino sin licencia es una plataforma que acepta jugadores desde España sin tener esa autorización, normalmente con licencias de otros territorios o sin ninguna.</p><p>Suelen promocionarse con bonos muy agresivos, aceptan pagos con criptomonedas y no aplican los controles que la normativa española exige para proteger al jugador.</p>'),
('Cómo reconocer un casino sin licencia','<ul><li><strong>No aparece en el listado oficial de operadores autorizados</strong> de la DGOJ.</li><li>Te deja jugar aunque estés <strong>inscrito en el RGIAJ</strong> (autoprohibición).</li><li>Ofrece <strong>bonos y límites de depósito</strong> fuera de lo habitual en España.</li><li>Los cargos aparecen en tu extracto <strong>con otro nombre</strong>.</li><li>Pone pegas para <strong>retirar</strong> tus ganancias o pide documentación repetidamente.</li></ul><p>Tienes más detalle en nuestra guía para <a href="/articulos/casinos-sin-licencia-espana-como-reconocerlos/">reconocer casinos sin licencia</a> y en la comparativa <a href="/articulos/casino-con-licencia-dgoj-vs-sin-licencia-diferencias/">DGOJ vs sin licencia</a>.</p>'),
('Riesgos de jugar en un casino sin licencia','<ul><li><strong>Sin protección del jugador:</strong> no hay un regulador español al que acudir.</li><li><strong>Retiradas bloqueadas:</strong> si te ocurre, mira <a href="/articulos/casino-bloquea-retirada-que-hacer/">qué hacer cuando un casino bloquea tu retirada</a>.</li><li><strong>Sin autoprohibición efectiva:</strong> el <a href="/articulos/rgiaj-autoprohibicion-casino-online-que-hacer/">RGIAJ</a> no se aplica en estas plataformas.</li><li><strong>Datos y pagos:</strong> das tu tarjeta a una empresa que no controla ninguna autoridad española.</li></ul>'),
('Puedes reclamar a tu banco: el chargeback','<p>Si pagaste con tarjeta Visa o Mastercard, puede existir una vía de reclamación a través de tu banco llamada <a href="/articulos/chargeback-casino-que-es-y-como-funciona/">chargeback</a>. El banco revisa los cargos con la red de la tarjeta y, si procede, el importe puede devolverse.</p><p>No es automático ni se puede garantizar: la decisión final es del banco. Pero puedes reclamar, y conviene hacerlo a tiempo: consulta los <a href="/articulos/plazo-chargeback-casino-120-dias/">plazos del chargeback</a>. También tienes cómo <a href="/articulos/como-reclamar-deposito-casino-tarjeta-visa-mastercard/">reclamar un depósito paso a paso</a> y, si los cargos no llevan el nombre del casino, <a href="/articulos/cargos-casino-extracto-bancario-otro-nombre/">cómo localizarlos en el extracto</a>.</p>'),
('Qué necesitas para empezar','<ol><li>Extractos bancarios en PDF con los depósitos.</li><li>Nombre del casino y, si puedes, capturas de tu cuenta y del saldo.</li><li>Fechas aproximadas de cada depósito.</li><li>Comunicaciones con el casino (emails, chats).</li></ol><p>Con eso estudiamos si tus cargos cumplen los requisitos. El estudio es gratuito y solo pagas si se recupera tu dinero; el coste exacto lo explicamos en <a href="/articulos/cuanto-cuesta-reclamar-dinero-casino-solo-pagas-si-recuperas/">cuánto cuesta reclamar</a>.</p>'),
('Si sientes que has perdido el control','<p>Si jugar te genera ansiedad o no consigues parar, pedir ayuda a tiempo marca la diferencia. En Equilibra tu Camino acompañamos a personas con problemas de juego, además de estudiar su reclamación.</p>'),
],
'faq':[('¿Qué es un casino sin licencia en España?','Es una plataforma de juego online que acepta jugadores desde España sin la licencia de la DGOJ exigida para operar en el país.'),
('¿Puedo recuperar el dinero perdido en un casino sin licencia?','Puedes reclamar. Si pagaste con tarjeta Visa o Mastercard puede existir una vía a través del banco (chargeback). Se estudia cada caso y no se puede garantizar el resultado.'),
('¿Qué plazo tengo para reclamar?','Los plazos del chargeback son limitados, por lo que conviene no esperar. Revisa nuestra guía de plazos y consulta tu caso cuanto antes.'),
('¿Y si pagué con criptomonedas?','El chargeback normalmente no aplica a pagos con criptomonedas; habría que valorar otras opciones caso por caso.'),
('¿Cuánto cuesta el estudio?','El estudio es gratuito y solo pagas si se recupera tu dinero.')],
},
]

CSS=open(os.path.join(ROOT,'_build','art.css')).read()
HEAD_TRACK='''<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','4078225929165773');fbq('track','PageView');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-T1LRM4ZX97"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-T1LRM4ZX97');</script>'''

def esc(s): return html.escape(s,quote=True)

def page(a):
    url=f"{BASE}/articulos/{a['slug']}/"
    toc=''.join(f'<li><a href="#s{i}">{esc(h)}</a></li>' for i,(h,_) in enumerate(a['body']))
    secs=''.join(f'<h2 id="s{i}">{esc(h)}</h2>{b}' for i,(h,b) in enumerate(a['body']))
    faq=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q,r in a['faq'])
    others=''.join(f'<li><a href="/articulos/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in A if o['slug']!=a['slug'])
    ld=json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"Article","headline":a['h1'],"description":a['desc'],"datePublished":DATE,"dateModified":DATE,"inLanguage":"es-ES","mainEntityOfPage":url,
       "author":{"@type":"Organization","name":"Equipo ETC","url":"https://app.equilibratucamino.com"},
       "publisher":{"@type":"Organization","name":"ETC — Equilibra tu camino","url":"https://app.equilibratucamino.com"}},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in a['faq']]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":BASE+"/"},
        {"@type":"ListItem","position":2,"name":a['title'],"item":url}]}
    ]},ensure_ascii=False)
    wa=f"https://wa.me/{WA}?text="+"Hola%2C%20quiero%20que%20estudi%C3%A9is%20mi%20caso%20de%20reclamaci%C3%B3n%20por%20dep%C3%B3sitos%20en%20un%20casino%20sin%20licencia."
    return f'''<!doctype html>
<html lang="es-ES"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{HEAD_TRACK}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>{esc(a['title'])} | ETC.</title>
<meta name="description" content="{esc(a['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article"><meta property="og:locale" content="es_ES">
<meta property="og:title" content="{esc(a['title'])}"><meta property="og:description" content="{esc(a['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="https://app.equilibratucamino.com/images/logo-etc.png">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head><body>
<header class="top"><div class="w"><a class="logo" href="/">ETC.</a><a class="wa" href="{wa}" target="_blank" rel="noopener" onclick="if(typeof fbq===\'function\')fbq(\'track\',\'Contact\')">WhatsApp</a></div></header>
<main class="w art">
<nav class="bc" aria-label="Migas de pan"><a href="/">Inicio</a> › <span>Artículos</span></nav>
<h1>{esc(a['h1'])}</h1>
<p class="meta">Por <strong>Equipo ETC</strong> · Actualizado el 19 de diciembre de 2026</p>
<p class="lead">{esc(a['lead'])}</p>
<nav class="toc" aria-label="Contenido"><strong>En este artículo</strong><ol>{toc}</ol></nav>
{secs}
<div class="cta"><h2>¿Quieres que estudiemos tu caso?</h2><p>Estudio gratuito y sin pagos por adelantado. Solo pagas si se recupera tu dinero.</p><a class="btn" href="/#solicitud">Revisar mi caso gratis</a></div>
<h2>Preguntas frecuentes</h2>
<div class="faq">{faq}</div>
<aside class="more"><strong>Sigue leyendo</strong><ul>{others}</ul></aside>
<aside class="more"><strong>Han hablado de nosotros</strong><ul><li><a href="https://www.publico.es/sociedad/algoritmo-adiccion-plan-bustinduy-frenar-enganche-juego-online.html" target="_blank" rel="noopener">Diario Público: el plan de Bustinduy para frenar el enganche al juego online</a></li><li><a href="https://www.publico.es/sociedad/ataque-nuclear-israel-nueva-pandemia-apuestas-insolitas-nuevo-casino-global.html" target="_blank" rel="noopener">Diario Público: apuestas insólitas y el nuevo casino global</a></li></ul></aside>
<p class="disc">Contenido informativo, no constituye asesoramiento legal ni garantiza resultados. Cada caso se estudia de forma individual.</p>
</main>
<footer><div class="w"><a href="/">Recuperar dinero de casinos sin licencia</a> · Un servicio de <a href="https://app.equilibratucamino.com">ETC — Equilibra tu camino</a> · <a href="https://equilibratucamino.com">equilibratucamino.com</a></div></footer>
</body></html>'''

for a in A:
    d=os.path.join(ROOT,'articulos',a['slug']); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(page(a))

# sitemap
urls=[(BASE+'/','1.0')]+[(f"{BASE}/articulos/{a['slug']}/",'0.8') for a in A]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{DATE}</lastmod><priority>{p}</priority></url>\n' for u,p in urls)+'</urlset>\n'
open(os.path.join(ROOT,'sitemap.xml'),'w').write(sm)

# home section
cards=''.join(f'<article class="card"><h3>{esc(a["title"])}</h3><p>{esc(a["desc"])}</p><a href="/articulos/{a["slug"]}/">Leer artículo →</a></article>' for a in A)
sec=f'<section class="block" id="articulos" style="padding-top:2rem">\n  <div class="wrap">\n    <div class="head"><span class="eyebrow">Artículos</span><h2>Guías para <span class="gi">recuperar tu dinero.</span></h2></div>\n    <div class="guides">{cards}</div>\n  </div>\n</section>\n\n'
p=os.path.join(ROOT,'index.html'); s=open(p,encoding='utf-8').read()
import re
s=re.sub(r'<section class="block" id="articulos".*?</section>\n\n','',s,flags=re.S)
s=s.replace('<section class="block" id="faq"',sec+'<section class="block" id="faq"',1)
open(p,'w',encoding='utf-8').write(s)
print('ok')
