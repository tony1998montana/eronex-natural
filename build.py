#!/usr/bin/env python3
"""Static site generator for Eronex SEO landing pages (Spanish)."""
import os, re, pathlib, datetime

SITE_URL = "https://eronex-natural.pages.dev"
BRAND = "Eronex"
YEAR = datetime.date.today().year

PAGES = [
    {
        "slug": "eronex-para-que-sirve",
        "title": "Eronex para qué sirve - Beneficios y usos del suplemento natural",
        "desc": "Descubre para qué sirve Eronex: un suplemento natural formulado para apoyar la salud de la próstata y mejorar el flujo urinario en hombres.",
        "h1": "Eronex para qué sirve",
        "kw": ["eronex para que sirve","eronex naturista","suplemento para la próstata","salud urinaria masculina"],
        "intro": "Eronex es un suplemento natural diseñado específicamente para hombres que buscan cuidar su próstata y mejorar su calidad de vida urinaria. Muchos usuarios preguntan para qué sirve Eronex y la respuesta se centra en una fórmula multifuncional que combina extractos vegetales, minerales y antioxidantes que actúan sobre la raíz de los síntomas asociados al agrandamiento prostático benigno.",
        "body": [
            ("Principales usos de Eronex", "Eronex se utiliza principalmente para aliviar molestias urinarias, reducir la inflamación prostática y mejorar el flujo de orina. Su fórmula naturista ayuda a combatir la necesidad de orinar muchas veces en la noche, el goteo después de orinar y la sensación de vaciado incompleto de la vejiga. Los ingredientes actúan de forma sinérgica para restaurar el equilibrio hormonal masculino y proteger el tejido prostático frente al estrés oxidativo."),
            ("Beneficios reportados por los usuarios", "Los hombres que incorporan Eronex a su rutina diaria suelen experimentar una mejora notable en pocos días: disminuyen los despertares nocturnos por ganas de orinar, el chorro se vuelve más fuerte y constante, desaparecen las molestias al orinar y aumenta la energía general. Al tratarse de un producto natural, Eronex es bien tolerado incluso por quienes toman otros medicamentos, aunque siempre recomendamos consultar con un profesional de la salud."),
            ("Cómo se toma Eronex", "La posología habitual es de una a dos cápsulas al día, preferentemente con las comidas principales y acompañadas de un vaso grande de agua. Un tratamiento completo oscila entre cuatro y ocho semanas, aunque muchos usuarios deciden continuar como mantenimiento por su excelente perfil de seguridad. La constancia es la clave para obtener resultados duraderos en el tratamiento natural para la próstata."),
            ("¿Por qué elegir un producto naturista?", "A diferencia de los fármacos convencionales que pueden provocar efectos secundarios como disfunción sexual o mareos, Eronex basa su eficacia en principios activos botánicos estudiados durante décadas. Esta filosofía naturista lo convierte en una opción atractiva para quienes prefieren soluciones integrales que respeten el organismo y ofrezcan resultados sostenibles a largo plazo."),
        ],
    },
    {
        "slug": "eronex-naturista",
        "title": "Eronex naturista - Suplemento 100% natural para la próstata",
        "desc": "Eronex naturista es la fórmula botánica más recomendada para apoyar la salud prostática. Descubre sus ingredientes y por qué funciona.",
        "h1": "Eronex naturista: el enfoque herbal para la próstata",
        "kw": ["eronex naturista","eronex naturista simi","producto natural para problemas de próstata","tratamiento natural para la próstata"],
        "intro": "Cuando hablamos de Eronex naturista nos referimos a una formulación elaborada exclusivamente con ingredientes de origen vegetal seleccionados por su acción sobre el sistema genitourinario masculino. Este enfoque herbal resulta ideal para hombres que buscan un tratamiento natural para la próstata sin los efectos adversos de la medicación sintética.",
        "body": [
            ("La filosofía naturista de Eronex", "La medicina naturista parte del principio de que el cuerpo tiene capacidad de autorregulación cuando recibe los nutrientes y compuestos botánicos adecuados. Eronex aplica esta filosofía incorporando plantas tradicionalmente utilizadas para la salud urinaria masculina, combinadas bajo estándares modernos de extracción y dosificación para maximizar su biodisponibilidad."),
            ("Ingredientes botánicos de Eronex", "La fórmula integra extractos de palma enana americana, semillas de calabaza, ortiga mayor, licopeno del tomate, zinc y selenio. Cada uno de estos componentes aporta beneficios específicos: antiinflamatorios, antioxidantes, moduladores hormonales y protectores celulares. La combinación permite abordar simultáneamente múltiples factores que contribuyen a los problemas urinarios en hombres."),
            ("Ventajas frente a fármacos", "Un producto natural para problemas de próstata como Eronex evita reacciones cruzadas con otros tratamientos, respeta la función sexual, no genera dependencia y puede emplearse de forma prolongada. Muchos usuarios que llegan al Eronex naturista simi u otras presentaciones lo hacen buscando precisamente esa seguridad que solo los preparados botánicos bien formulados pueden ofrecer."),
            ("Resultados esperables", "Con una toma constante durante al menos cuatro semanas, los hombres perciben menos urgencia urinaria, reducción del goteo después de orinar, disminución de los despertares nocturnos y una clara mejora en el bienestar general. La naturaleza herbal del producto permite integrarlo en estilos de vida activos sin interferir con la rutina."),
        ],
    },
    {
        "slug": "eronex-mercado-libre",
        "title": "Eronex en Mercado Libre - Dónde comprar original y seguro",
        "desc": "¿Puedes comprar Eronex en Mercado Libre? Conoce las opciones oficiales y cómo evitar imitaciones al adquirir este suplemento natural.",
        "h1": "Eronex en Mercado Libre: guía de compra segura",
        "kw": ["eronex mercado libre","eronex","comprar eronex"],
        "intro": "Muchos consumidores buscan Eronex en Mercado Libre debido a la popularidad de esta plataforma en Latinoamérica. En esta guía te explicamos qué debes tener en cuenta para adquirir el producto original, evitar imitaciones y aprovechar las mejores ofertas disponibles.",
        "body": [
            ("Disponibilidad en Mercado Libre", "Eronex puede encontrarse en distintas publicaciones de Mercado Libre, aunque la disponibilidad varía según el país y el stock de los distribuidores autorizados. Antes de comprar, verifica la reputación del vendedor, las fotos del empaque y los comentarios de otros compradores para asegurarte de recibir el producto auténtico."),
            ("Cómo identificar un Eronex original", "El empaque original incluye el nombre del producto, lote, fecha de vencimiento y datos del fabricante. Si el precio es demasiado bajo o el vendedor no proporciona información verificable, lo más prudente es buscar otra fuente. La fórmula naturista de Eronex pierde eficacia si se sustituyen ingredientes, por lo que adquirir la versión legítima es clave para obtener resultados."),
            ("Alternativa: sitio web oficial", "La manera más segura de comprar Eronex es a través del sitio web oficial del fabricante, donde encontrarás promociones, pagos contra entrega y garantía de autenticidad. Si Mercado Libre no dispone del producto en tu país, el canal oficial suele ofrecer envío directo a domicilio con seguimiento."),
            ("Precios y promociones", "El precio de Eronex varía según la presentación (tratamiento básico, intensivo o completo). En Mercado Libre podrías encontrar descuentos puntuales, pero el canal oficial ofrece packs con mayor ahorro. Compara siempre y calcula el costo por cápsula para tomar la mejor decisión sobre tu suplemento para la próstata."),
        ],
    },
    {
        "slug": "eronex-farmacias-similares",
        "title": "Eronex en Farmacias Similares - Disponibilidad y alternativas",
        "desc": "¿Venden Eronex en Farmacias Similares? Conoce las opciones de compra, precios y cómo encontrar el suplemento original.",
        "h1": "Eronex en Farmacias Similares",
        "kw": ["eronex farmacias similares","eronex naturista simi","pastillas para la próstata en farmacias"],
        "intro": "La pregunta sobre la disponibilidad de Eronex en Farmacias Similares es frecuente entre los hombres mexicanos interesados en cuidar su próstata. Aquí resolvemos las dudas más habituales y te indicamos las vías oficiales de adquisición.",
        "body": [
            ("Presencia en cadenas farmacéuticas", "Farmacias Similares es una de las cadenas con mayor cobertura en México. La línea naturista Simi ofrece productos herbales afines a la salud urinaria, aunque Eronex en su presentación original no siempre está disponible en todas las sucursales. La recomendación es preguntar directamente en la farmacia más cercana o consultar la línea naturista oficial del producto."),
            ("Qué hacer si no lo encuentras", "Si Eronex no se encuentra en Farmacias Similares, puedes adquirirlo a través de la web oficial, que realiza envíos a todo el país. También existen distribuidores autorizados con presencia online que garantizan la autenticidad del producto. Desconfía de ofertas en redes sociales sin respaldo oficial."),
            ("Comparación con pastillas para la próstata en farmacias", "Las pastillas para la próstata disponibles en farmacias convencionales suelen requerir receta y pueden incluir principios activos con efectos secundarios. Eronex, al ser un suplemento naturista, se adquiere sin receta y es bien tolerado, lo que lo convierte en una opción accesible para quienes buscan alternativas naturales."),
            ("Precio aproximado", "El precio de Eronex en farmacias puede ser ligeramente superior al del canal oficial debido a los márgenes de distribución. Evaluar el costo total del tratamiento y no solo el precio por envase te permitirá tomar una decisión informada sobre tu inversión en salud."),
        ],
    },
    {
        "slug": "problemas-para-orinar-hombres",
        "title": "Problemas para orinar en hombres - Causas y soluciones naturales",
        "desc": "Los problemas para orinar en hombres suelen relacionarse con la próstata. Descubre causas, síntomas y tratamientos naturales eficaces.",
        "h1": "Problemas para orinar en hombres: guía completa",
        "kw": ["problemas para orinar hombres","problemas para orinar en hombres","problemas urinarios hombres mayores de 40"],
        "intro": "Los problemas para orinar en hombres son una señal frecuente de alteraciones en la próstata o en el sistema urinario. Reconocer los síntomas a tiempo y actuar con un tratamiento natural para la próstata puede marcar la diferencia en la calidad de vida.",
        "body": [
            ("Síntomas más habituales", "Entre las manifestaciones más comunes se encuentran la dificultad para iniciar la micción, el chorro urinario débil, la sensación de vaciado incompleto, la urgencia repentina, el goteo después de orinar y la necesidad de orinar muchas veces en la noche. Estos síntomas pueden aparecer de forma progresiva, por lo que muchos hombres los normalizan hasta que interfieren con el descanso."),
            ("Principales causas", "La causa más frecuente en hombres mayores de 40 años es la hiperplasia prostática benigna, un agrandamiento de la próstata que comprime la uretra. Otras causas incluyen prostatitis, infecciones urinarias, cálculos renales y, en casos menos frecuentes, problemas neurológicos. Un diagnóstico adecuado es fundamental para elegir el tratamiento."),
            ("Soluciones naturales", "Eronex ofrece una solución naturista basada en extractos botánicos que reducen la inflamación prostática, mejoran el flujo urinario y protegen la vejiga. Complementar el suplemento con cambios en el estilo de vida —reducir cafeína y alcohol, mantenerse activo, controlar el peso— potencia los resultados de forma considerable."),
            ("Cuándo consultar al médico", "Si los problemas urinarios aparecen de forma súbita, se acompañan de sangre, dolor intenso o fiebre, debes acudir a urgencias. En casos de progresión lenta, un urólogo puede recomendar pruebas como el PSA, ecografía o uroflujometría para descartar patologías más serias antes de iniciar un tratamiento natural."),
        ],
    },
    {
        "slug": "tratamiento-natural-prostata",
        "title": "Tratamiento natural para la próstata - Guía y productos recomendados",
        "desc": "Conoce el mejor tratamiento natural para la próstata con hierbas, nutrientes y hábitos que alivian los síntomas y mejoran la salud urinaria.",
        "h1": "Tratamiento natural para la próstata",
        "kw": ["tratamiento natural para la prostata","tratamiento natural para la próstata","próstata agrandada tratamiento natural"],
        "intro": "Elegir un tratamiento natural para la próstata permite abordar los síntomas del agrandamiento prostático sin recurrir a fármacos con efectos secundarios marcados. Una combinación de fitoterapia, nutrición adecuada y suplementos como Eronex puede ofrecer resultados sobresalientes.",
        "body": [
            ("Fitoterapia esencial", "Las plantas más estudiadas para la próstata son la palma enana americana (Serenoa repens), la ortiga mayor (Urtica dioica), el pygeum africanum y las semillas de calabaza. Estos extractos modulan la enzima 5-alfa reductasa, reducen la inflamación y mejoran el tono del músculo detrusor de la vejiga, facilitando así el vaciado urinario."),
            ("Nutrientes clave", "El zinc, el selenio, la vitamina E y el licopeno son nutrientes fundamentales para la salud prostática. Eronex integra estos elementos en proporciones equilibradas para potenciar la regeneración celular y ofrecer una protección antioxidante completa. Una dieta rica en frutos secos, pescados azules y vegetales de hoja verde complementa perfectamente el tratamiento."),
            ("Hábitos que marcan la diferencia", "Mantener un peso saludable, practicar ejercicio aeróbico y fortalecer el suelo pélvico ayudan a prevenir y aliviar los síntomas. Evitar el alcohol, las comidas muy condimentadas y la cafeína por la tarde reduce la irritación vesical. Dormir bien y gestionar el estrés también inciden positivamente sobre la función urinaria."),
            ("Cómo integrar Eronex", "Eronex actúa como pilar central del tratamiento natural para la próstata: aporta en una sola cápsula los principales fitoingredientes y micronutrientes necesarios. Con una toma constante durante al menos ocho semanas, los cambios son palpables y sostenibles en el tiempo."),
        ],
    },
    {
        "slug": "remedios-orinar-frecuentemente",
        "title": "Remedios para orinar frecuentemente - Alivio natural y efectivo",
        "desc": "Descubre los mejores remedios para orinar frecuentemente: plantas, cambios de hábitos y suplementos naturales que restauran el confort urinario.",
        "h1": "Remedios para orinar frecuentemente",
        "kw": ["remedios para orinar frecuentemente","necesidad de orinar muchas veces en la noche","cómo mejorar el flujo urinario"],
        "intro": "La urgencia urinaria y la necesidad de orinar muchas veces en la noche afectan el descanso y el rendimiento diario. Afortunadamente, existen remedios para orinar frecuentemente que combinan hierbas, hidratación consciente y suplementos naturales.",
        "body": [
            ("Plantas con acción diurética equilibrada", "La cola de caballo, el diente de león y el arándano rojo ayudan a limpiar las vías urinarias y a prevenir infecciones. Combinadas con plantas específicas para la próstata como la palma enana americana, crean un efecto sinérgico que reduce la frecuencia sin deshidratar."),
            ("Hábitos para reducir la frecuencia", "Distribuir la ingesta de líquidos a lo largo del día, evitar beber en exceso dos horas antes de dormir, limitar la cafeína y el alcohol, y entrenar la vejiga postergando voluntariamente la micción son técnicas efectivas. La reeducación vesical requiere paciencia pero da resultados en pocas semanas."),
            ("Eronex como aliado", "Eronex contiene extractos que tonifican el músculo detrusor y reducen la inflamación prostática, dos factores que inciden directamente sobre la frecuencia urinaria. Incorporarlo como remedio natural permite atacar la causa y no solo el síntoma, ofreciendo alivio sostenido."),
            ("Ejercicios de Kegel", "Fortalecer el suelo pélvico con ejercicios de Kegel mejora el control de la vejiga y reduce los episodios de urgencia. Realizar tres series de quince contracciones al día durante ocho semanas produce mejoras claras en la mayoría de los hombres con problemas urinarios."),
        ],
    },
    {
        "slug": "suplemento-prostata",
        "title": "Suplemento para la próstata - Cómo elegir el mejor en 2024",
        "desc": "Guía para escoger un suplemento para la próstata eficaz, seguro y con ingredientes respaldados por la ciencia. Descubre por qué Eronex destaca.",
        "h1": "Suplemento para la próstata: qué debe contener",
        "kw": ["suplemento para la próstata","cápsulas para la próstata","producto natural para problemas de próstata"],
        "intro": "Elegir un suplemento para la próstata requiere conocer los principios activos que realmente funcionan y evitar marcas que solo prometen sin respaldo. En esta guía te explicamos qué ingredientes debe incluir un buen producto y por qué Eronex marca la diferencia.",
        "body": [
            ("Ingredientes imprescindibles", "Un suplemento para la próstata de calidad debe incluir palma enana americana estandarizada al 85-95% en ácidos grasos, ortiga, pygeum, zinc y selenio. La presencia de licopeno y vitamina E añade protección antioxidante. Eronex incorpora todos estos elementos en dosis clínicamente relevantes."),
            ("Formato y biodisponibilidad", "Las cápsulas para la próstata son el formato más eficaz porque protegen los principios activos del ácido gástrico y liberan los extractos en el intestino delgado, donde la absorción es óptima. Evita comprimidos sin cubierta entérica o polvos con baja estandarización."),
            ("Seguridad y tolerancia", "Un buen producto natural para problemas de próstata debe ser bien tolerado incluso con uso prolongado. Eronex es un suplemento suave que no interfiere con la función sexual y puede utilizarse durante varios meses sin efectos adversos significativos, siempre bajo supervisión si existen otras patologías."),
            ("Reseñas y evidencia", "Antes de comprar, consulta reseñas verificadas y estudios publicados sobre los ingredientes. La combinación presente en Eronex cuenta con décadas de investigación clínica, lo que ofrece garantías de eficacia respaldadas por literatura científica seria."),
        ],
    },
    {
        "slug": "desinflamar-prostata-rapido",
        "title": "Cómo desinflamar la próstata rápidamente - Métodos naturales",
        "desc": "Aprende cómo desinflamar la próstata rápidamente con hierbas, alimentación y suplementos. Alivio en días, resultados duraderos con Eronex.",
        "h1": "Cómo desinflamar la próstata rápidamente",
        "kw": ["cómo desinflamar la próstata rápidamente","tratamiento natural para la próstata","suplemento para la próstata"],
        "intro": "Saber cómo desinflamar la próstata rápidamente es una prioridad para los hombres que sufren molestias urinarias recurrentes. Con un enfoque combinado de fitoterapia, alimentación antiinflamatoria y suplementación, el alivio puede notarse en cuestión de días.",
        "body": [
            ("Paso 1: reducir la inflamación con plantas", "La palma enana americana y la ortiga presentes en Eronex actúan rápidamente sobre el tejido prostático inflamado. A diferencia de los antiinflamatorios sintéticos, no dañan la mucosa gástrica ni alteran la presión arterial, por lo que pueden utilizarse durante el tiempo necesario."),
            ("Paso 2: alimentación antiinflamatoria", "Incluye pescado azul (sardinas, salmón), aguacate, nueces, aceite de oliva virgen extra, cúrcuma y vegetales crucíferos. Evita ultraprocesados, azúcares refinados, carnes rojas en exceso y fritos. Esta dieta crea un entorno corporal que favorece la desinflamación prostática."),
            ("Paso 3: hidratación y eliminación", "Bebe agua de forma constante pero moderada, evitando beber grandes cantidades de golpe. Infusiones de cola de caballo o arándano rojo potencian la eliminación de toxinas y calman la mucosa urinaria, complementando el efecto del suplemento."),
            ("Paso 4: descanso y movimiento", "Dormir lo suficiente y realizar caminatas diarias de 30 minutos reducen el cortisol, una hormona que amplifica la inflamación. El ejercicio moderado también mejora la circulación pélvica, factor esencial para la salud prostática."),
        ],
    },
    {
        "slug": "prostata-agrandada-tratamiento-natural",
        "title": "Próstata agrandada tratamiento natural - Opciones efectivas",
        "desc": "Conoce las mejores opciones de tratamiento natural para la próstata agrandada. Hierbas, nutrientes y suplementos como Eronex que funcionan.",
        "h1": "Próstata agrandada: tratamiento natural efectivo",
        "kw": ["próstata agrandada tratamiento natural","hiperplasia prostática benigna remedios","tratamiento natural para la próstata"],
        "intro": "La próstata agrandada o hiperplasia prostática benigna afecta a la mayoría de los hombres mayores de 50 años. Un tratamiento natural bien diseñado puede controlar los síntomas, frenar el avance y evitar la necesidad de medicación agresiva.",
        "body": [
            ("Entender la hiperplasia prostática benigna", "La hiperplasia prostática benigna consiste en un crecimiento no canceroso de la próstata que comprime la uretra. Sus causas están ligadas al envejecimiento, cambios hormonales y factores genéticos. Aunque es benigna, sus síntomas urinarios pueden afectar seriamente la calidad de vida."),
            ("Hierbas con evidencia clínica", "Los extractos de palma enana americana, pygeum africanum, ortiga mayor y semillas de calabaza cuentan con múltiples ensayos clínicos que demuestran su capacidad para reducir síntomas urinarios. Eronex combina estas plantas en dosis eficaces para obtener un efecto sinérgico óptimo."),
            ("Protocolo recomendado", "Un tratamiento natural para la próstata agrandada debe durar al menos tres meses para evaluar resultados. Iniciar con dos cápsulas diarias de Eronex, acompañadas de una dieta antiinflamatoria y ejercicio, suele producir mejoras mensurables en el cuestionario IPSS antes de las seis semanas."),
            ("Monitoreo médico", "Aunque el enfoque sea natural, es fundamental mantener controles anuales con el urólogo, incluyendo tacto rectal y análisis de PSA. La medicina natural y la medicina convencional son complementarias, no excluyentes, cuando el objetivo es preservar la salud prostática a largo plazo."),
        ],
    },
    {
        "slug": "pastillas-prostata-farmacias",
        "title": "Pastillas para la próstata en farmacias - Opciones y comparativa",
        "desc": "Análisis de las pastillas para la próstata disponibles en farmacias. Comparamos opciones convencionales y naturales como Eronex.",
        "h1": "Pastillas para la próstata en farmacias",
        "kw": ["pastillas para la próstata en farmacias","cápsulas para la próstata","eronex farmacias similares"],
        "intro": "Las pastillas para la próstata en farmacias incluyen tanto fármacos sintéticos como suplementos naturales. Conocer sus diferencias te permitirá elegir la opción que mejor se adapte a tu situación y expectativas.",
        "body": [
            ("Fármacos convencionales", "Los alfabloqueantes (tamsulosina, alfuzosina) relajan el músculo de la próstata y facilitan la micción. Los inhibidores de la 5-alfa reductasa (finasterida, dutasterida) reducen el tamaño prostático. Ambos son eficaces pero pueden provocar efectos adversos como disminución de la libido, mareos o alteraciones en la eyaculación."),
            ("Suplementos naturales en farmacia", "Cada vez más farmacias ofrecen cápsulas para la próstata basadas en fitoterapia. Estos productos no requieren receta, son seguros y pueden combinarse con otros tratamientos. Eronex representa una opción premium dentro de esta categoría gracias a su formulación completa."),
            ("Comparativa de eficacia", "En síntomas leves a moderados, los suplementos naturales ofrecen resultados similares a los fármacos convencionales con un perfil de seguridad muy superior. En síntomas severos, la combinación de ambos enfoques bajo supervisión médica suele dar los mejores resultados a largo plazo."),
            ("Cómo elegir", "Considera la gravedad de tus síntomas, tu historial médico, los medicamentos que ya tomas y tus preferencias personales. Si buscas un producto seguro, de uso prolongado y sin efectos secundarios, Eronex es una excelente opción que puedes encontrar en farmacias y canales oficiales."),
        ],
    },
    {
        "slug": "orinar-muchas-veces-noche",
        "title": "Necesidad de orinar muchas veces en la noche - Causas y solución",
        "desc": "La nicturia interrumpe el sueño y agota. Conoce por qué ocurre y cómo un tratamiento natural como Eronex puede resolver la necesidad de orinar de noche.",
        "h1": "Necesidad de orinar muchas veces en la noche",
        "kw": ["necesidad de orinar muchas veces en la noche","remedios para orinar frecuentemente","problemas urinarios hombres mayores de 40"],
        "intro": "Despertar varias veces por la noche para orinar —nicturia— es uno de los síntomas más molestos del agrandamiento prostático. No solo altera el sueño sino que impacta en la salud general. Identificar la causa y aplicar un tratamiento adecuado restaura el descanso.",
        "body": [
            ("Por qué ocurre la nicturia", "La próstata agrandada reduce la capacidad funcional de la vejiga: incluso con poca orina, el estímulo para vaciarla es intenso. Además, los cambios hormonales en hombres maduros pueden alterar la producción nocturna de orina, sumando episodios de micción. Problemas cardiovasculares y diabetes también contribuyen."),
            ("Medidas nocturnas eficaces", "Evita beber grandes cantidades de agua, té o alcohol dos horas antes de acostarte. Vacía la vejiga justo antes de dormir y eleva las piernas por la tarde durante 20 minutos para reducir la retención de líquidos en extremidades que luego se movilizan por la noche."),
            ("El papel de Eronex", "Eronex reduce la inflamación prostática, mejora la capacidad funcional vesical y disminuye la urgencia urinaria. La mayoría de los hombres notan una clara reducción de los despertares nocturnos en las primeras dos semanas de tratamiento, lo que repercute en un sueño más profundo y reparador."),
            ("Hábitos de sueño", "Mantener una rutina estable, una habitación fresca y oscura, y evitar pantallas antes de dormir refuerzan la calidad del descanso. Al combinar higiene del sueño con el suplemento naturista, los resultados son notablemente más rápidos."),
        ],
    },
    {
        "slug": "dolor-al-orinar-hombres",
        "title": "Dolor al orinar en hombres - Causas, tratamiento y prevención",
        "desc": "El dolor al orinar en hombres puede indicar infecciones o problemas prostáticos. Descubre causas, tratamientos y cómo Eronex apoya la salud urinaria.",
        "h1": "Dolor al orinar en hombres: causas y tratamiento",
        "kw": ["dolor al orinar hombres causas y tratamiento","infección urinaria en hombres tratamiento","salud urinaria masculina"],
        "intro": "El dolor al orinar —disuria— es un síntoma que no debe ignorarse. En los hombres suele relacionarse con infecciones urinarias, prostatitis o alteraciones prostáticas. Un diagnóstico certero y un tratamiento integral permiten recuperar el confort rápidamente.",
        "body": [
            ("Causas más frecuentes", "Las infecciones urinarias bacterianas son la causa más común, especialmente en hombres mayores. La prostatitis aguda o crónica, los cálculos urinarios y las enfermedades de transmisión sexual también pueden provocar ardor al orinar. En algunos casos, irritaciones químicas por jabones o lubricantes son responsables."),
            ("Tratamiento de la infección urinaria en hombres", "Cuando existe infección confirmada, el tratamiento requiere antibióticos prescritos por un médico. Además, beber abundante agua, evitar irritantes y apoyarse en plantas como el arándano rojo y la gayuba ayuda a restaurar el equilibrio del tracto urinario. Eronex puede acompañar la recuperación al mejorar la función prostática."),
            ("Prevención a largo plazo", "Mantener una higiene adecuada, no retener la orina, hidratarse correctamente y tratar a tiempo cualquier molestia urinaria son claves para evitar recurrencias. Los hombres con antecedentes prostáticos deben incorporar un suplemento naturista de mantenimiento como Eronex."),
            ("Cuándo buscar atención urgente", "Si el dolor al orinar se acompaña de fiebre alta, sangre en la orina, dolor lumbar intenso o imposibilidad para orinar, debes acudir a urgencias de inmediato. Estas señales pueden indicar pielonefritis o retención aguda que requieren tratamiento hospitalario."),
        ],
    },
    {
        "slug": "hiperplasia-prostatica-benigna-remedios",
        "title": "Hiperplasia prostática benigna remedios naturales eficaces",
        "desc": "Descubre los mejores remedios para la hiperplasia prostática benigna. Fitoterapia, hábitos y suplementos como Eronex para aliviar los síntomas.",
        "h1": "Hiperplasia prostática benigna: remedios naturales",
        "kw": ["hiperplasia prostática benigna remedios","próstata agrandada tratamiento natural","goteo después de orinar hombres"],
        "intro": "La hiperplasia prostática benigna (HPB) es la condición prostática más frecuente en hombres mayores. Existen remedios naturales efectivos capaces de aliviar síntomas como el goteo después de orinar, la urgencia y el flujo urinario débil sin recurrir a fármacos agresivos.",
        "body": [
            ("Fitoterapia como primera línea", "Las plantas medicinales ofrecen una primera línea de tratamiento segura y eficaz. La palma enana americana cuenta con estudios que muestran reducciones del 40-50% en los síntomas urinarios tras 12 semanas de uso. Combinada con ortiga y pygeum, la eficacia aumenta significativamente."),
            ("Nutrición orientada a la próstata", "Aumentar el consumo de tomate cocinado (licopeno), frutos secos (zinc), semillas de calabaza y té verde crea un entorno nutricional favorable. Reducir la carne roja, el alcohol y las grasas saturadas alivia la carga inflamatoria sobre la próstata."),
            ("Ejercicio y control del peso", "El sobrepeso aumenta la producción de estrógenos que agravan la HPB. Mantener un IMC saludable y practicar ejercicio aeróbico tres a cinco veces por semana mejora los síntomas notablemente. El ciclismo prolongado puede irritar la próstata, así que conviene usar sillines ergonómicos."),
            ("Eronex como remedio integral", "Eronex reúne los principales remedios para hiperplasia prostática benigna en una sola cápsula: extractos botánicos estandarizados, minerales y antioxidantes. Su toma diaria durante al menos tres meses ofrece resultados consistentes y seguros."),
        ],
    },
    {
        "slug": "salud-urinaria-masculina",
        "title": "Salud urinaria masculina - Consejos para cuidarla a cualquier edad",
        "desc": "Guía completa sobre salud urinaria masculina: prevención, síntomas de alerta, hábitos saludables y el papel de Eronex en el cuidado prostático.",
        "h1": "Salud urinaria masculina: cuidados esenciales",
        "kw": ["salud urinaria masculina","problemas urinarios hombres mayores de 40","cómo mejorar el flujo urinario"],
        "intro": "La salud urinaria masculina depende de múltiples factores: próstata saludable, vejiga funcional, hidratación adecuada y ausencia de infecciones. Cuidarla desde jóvenes previene problemas en la madurez y garantiza calidad de vida.",
        "body": [
            ("Hábitos diarios protectores", "Beber entre 1.5 y 2 litros de agua al día, no retener la orina, practicar una higiene íntima adecuada y evitar ropa interior excesivamente ajustada son hábitos básicos. La actividad física regular mejora la circulación pélvica y reduce el riesgo de problemas prostáticos."),
            ("Alimentación y próstata", "Los hombres con dieta mediterránea presentan menos problemas prostáticos que quienes siguen patrones occidentales ricos en ultraprocesados. Incorporar pescado azul, aceite de oliva virgen, frutas, vegetales crucíferos y frutos secos se traduce en una próstata más saludable."),
            ("Signos de alerta", "Cambios en el flujo urinario, urgencia repentina, goteo después de orinar, dolor al orinar, sangre en la orina o despertares nocturnos frecuentes son señales que requieren evaluación médica. En hombres mayores de 40 años, los controles urológicos anuales son recomendables."),
            ("Prevención con Eronex", "Incluso sin síntomas, los hombres a partir de los 45 años pueden beneficiarse de un suplemento naturista preventivo como Eronex durante periodos de 8 a 12 semanas anuales. Esta estrategia contribuye a mantener la próstata en buen estado y retrasar el inicio de molestias urinarias."),
        ],
    },
]


def nav_links(current_slug):
    items = []
    for p in PAGES:
        cls = ' class="active"' if p["slug"] == current_slug else ""
        items.append(f'<li{cls}><a href="/{p["slug"]}.html">{p["h1"]}</a></li>')
    return "\n".join(items)


def related(current_slug, n=4):
    others = [p for p in PAGES if p["slug"] != current_slug]
    # pick first N
    return others[:n]


CSS = """*,*::before,*::after{box-sizing:border-box}
body{margin:0;font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;line-height:1.65;color:#1f2937;background:#f9fafb}
a{color:#0b6e4f;text-decoration:none}a:hover{text-decoration:underline}
header{background:#0b6e4f;color:#fff;padding:1.2rem 1rem}
header .wrap{max-width:1100px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1rem}
header h1,header .logo{margin:0;font-size:1.5rem}
header a{color:#fff}
nav.main{background:#0a5c42}
nav.main ul{max-width:1100px;margin:0 auto;padding:.6rem 1rem;list-style:none;display:flex;flex-wrap:wrap;gap:.2rem .9rem}
nav.main li{font-size:.85rem}
nav.main a{color:#e6fff5}
nav.main li.active a{text-decoration:underline;font-weight:600}
main{max-width:900px;margin:2rem auto;padding:0 1rem;background:#fff;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,.04)}
main .inner{padding:2rem 1.6rem}
h1.page{margin-top:0;font-size:2rem;color:#0b3d2e}
h2{color:#0b3d2e;margin-top:2rem}
.hero{background:linear-gradient(135deg,#0b6e4f,#13a375);color:#fff;padding:2rem;border-radius:12px;margin-bottom:2rem}
.hero h1{margin:0 0 .8rem;color:#fff}
.hero p{margin:0;font-size:1.05rem}
.cta{display:inline-block;margin-top:1rem;background:#ffb02e;color:#1f2937;padding:.8rem 1.4rem;border-radius:8px;font-weight:700}
.cta:hover{background:#ffc14d;text-decoration:none}
.related{background:#f0fdf4;border-left:4px solid #0b6e4f;padding:1rem 1.2rem;margin-top:2rem;border-radius:6px}
.related ul{margin:.4rem 0 0;padding-left:1.2rem}
footer{text-align:center;padding:1.6rem 1rem;color:#6b7280;font-size:.9rem}
footer a{color:#0b6e4f}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:1.5rem 0}
.card{background:#f9fafb;border:1px solid #e5e7eb;padding:1rem;border-radius:8px}
.card h3{margin:.2rem 0 .4rem;font-size:1rem}
@media(max-width:640px){main .inner{padding:1.4rem 1rem}h1.page{font-size:1.5rem}}
"""


def layout(title, desc, slug, body_html, canonical, schema_extra=""):
    nav = nav_links(slug)
    rel = related(slug)
    rel_html = "".join(f'<li><a href="/{p["slug"]}.html">{p["h1"]}</a></li>' for p in rel)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="es_ES">
<link rel="stylesheet" href="/assets/style.css">
{schema_extra}
</head>
<body>
<header class="site">
  <div class="container row">
    <a href="/" class="logo">[ {BRAND.upper()} ]</a>
    <a href="/#pedido" class="btn">Hacer pedido</a>
  </div>
</header>
<nav class="main" aria-label="Navegación principal"><ul>{nav}</ul></nav>
<main class="article"><div class="inner">
{body_html}
<aside class="related"><strong>Sigue leyendo:</strong><ul>{rel_html}</ul></aside>
</div></main>
<footer class="site">
  <div class="container">
    <p>© {YEAR} {BRAND} · Información con fines educativos · Consulta siempre a un profesional de la salud · <a href="/sitemap.xml">Sitemap</a></p>
  </div>
</footer>
</body></html>"""


def build_page(p):
    canonical = f"{SITE_URL}/{p['slug']}.html"
    sections = "".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in p["body"])
    faq = f"""<h2>Preguntas frecuentes</h2>
<p><strong>¿En cuánto tiempo se notan los resultados con {BRAND}?</strong> La mayoría de los usuarios perciben mejoras entre la segunda y la cuarta semana de uso continuado, aunque la respuesta puede variar según la severidad de los síntomas y el estado general de salud. Para consolidar resultados se recomienda completar un ciclo mínimo de ocho semanas.</p>
<p><strong>¿{BRAND} tiene efectos secundarios?</strong> Al ser una fórmula naturista, {BRAND} presenta un excelente perfil de seguridad. En casos aislados pueden aparecer molestias digestivas leves que desaparecen al tomar el producto con las comidas. Si estás bajo tratamiento médico, consulta con tu profesional de la salud antes de iniciar cualquier suplemento.</p>"""
    body = f"""
<h1 class="page">{p['h1']}</h1>
<p><em>Palabras clave: {', '.join(p['kw'])}</em></p>
<p>{p['intro']}</p>
{sections}
{faq}
<p><a class="cta" href="/">Conoce más sobre {BRAND}</a></p>
"""
    schema = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Article","headline":"{p['h1']}","description":"{p['desc']}","inLanguage":"es","author":{{"@type":"Organization","name":"{BRAND}"}},"publisher":{{"@type":"Organization","name":"{BRAND}"}},"mainEntityOfPage":"{canonical}"}}
</script>"""
    return layout(p["title"], p["desc"], p["slug"], body, canonical, schema)


def build_home():
    canonical = f"{SITE_URL}/"
    title = f"Comprar {BRAND} al mejor precio - Suplemento natural para la próstata"
    desc = f"{BRAND} es el suplemento naturista que alivia la inflamación prostática, mejora el flujo urinario y recupera la vitalidad masculina. Pídelo con 50% de descuento."
    nav = nav_links("")
    seo_links = "".join(f'<li><a href="/{p["slug"]}.html">{p["h1"]}</a></li>' for p in PAGES)
    schema = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Product","name":"{BRAND}","description":"Suplemento natural para el cuidado de la próstata y la salud urinaria masculina.","brand":{{"@type":"Brand","name":"{BRAND}"}},"offers":{{"@type":"Offer","priceCurrency":"MXN","price":"690","availability":"https://schema.org/InStock","url":"{canonical}"}}}}
</script>"""
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="es_ES">
<link rel="stylesheet" href="/assets/style.css">
{schema}
</head>
<body>
<header class="site">
  <div class="container row">
    <a href="/" class="logo">[ {BRAND.upper()} ]</a>
    <a href="#pedido" class="btn">Hacer pedido</a>
  </div>
</header>
<nav class="main" aria-label="Guías SEO"><ul>{nav}</ul></nav>

<section class="block1">
  <div class="container">
    <div class="block1-top">
      <div class="block1__brand">[ {BRAND.upper()} ]</div>
      <ul class="block1-top-list">
        <li class="block1-top-item">Fórmula 100% de origen natural</li>
        <li class="block1-top-item">Indicado para inflamación prostática aguda y crónica</li>
        <li class="block1-top-item">Actúa en cualquier fase del proceso inflamatorio</li>
      </ul>
    </div>
    <div class="block1-main">
      <div class="hero-img">🌿</div>
      <div>
        <h1 class="block1-main-title"><span class="active-color">{BRAND}</span> ayuda a aliviar los síntomas de la prostatitis y a recuperar la potencia masculina</h1>
        <h4 class="block1-main-subtitle">En un curso individual {BRAND} contribuye a:</h4>
        <ul class="block1-main-list">
          <li class="block1-main-item">
            <p class="block1-main-text">Reducir la inflamación de la próstata de forma integral</p>
            <p class="block1-main-text block1-main-text_light">(disminuye la congestión pélvica y normaliza el tamaño prostático)</p>
          </li>
          <li class="block1-main-item">
            <p class="block1-main-text">Recuperar la erección y el deseo sexual de forma segura</p>
            <p class="block1-main-text block1-main-text_light">(favorece la producción natural de testosterona y mejora la libido)</p>
          </li>
          <li class="block1-main-item">
            <p class="block1-main-text">Consolidar los resultados por varios años con cursos repetidos</p>
            <p class="block1-main-text block1-main-text_light">(ataca las causas de la inflamación y de la disfunción eréctil)</p>
          </li>
        </ul>
        <div class="block1-bottom">
          <a href="#pedido" class="btn">Hacer pedido</a>
          <div class="block1-sale">
            <span>Descuento de</span>
            <span class="block1-sale-number">-50%</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block2">
  <div class="container">
    <h2 class="title center">La próstata inflamada puede afectar seriamente la salud masculina</h2>
    <p class="center muted">Datos aproximados según encuestas a urólogos y sexólogos:</p>
    <ul class="block2-list">
      <li class="block2-item">
        <div class="block2-item-circle">👨</div>
        <p class="block2-item-title">20 – 35 años</p>
        <p class="block2-item-text block2-item-text_border">alrededor del 45% presenta signos de inflamación prostática</p>
        <p class="block2-item-text">Consecuencia: impotencia en el 20% de los casos</p>
      </li>
      <li class="block2-item">
        <div class="block2-item-circle">👨‍💼</div>
        <p class="block2-item-title">30 – 50 años</p>
        <p class="block2-item-text block2-item-text_border">aproximadamente el 75% tiene algún grado de prostatitis</p>
        <p class="block2-item-text">Consecuencia: impotencia en el 40% de los casos</p>
      </li>
      <li class="block2-item">
        <div class="block2-item-circle">👴</div>
        <p class="block2-item-title">más de 50 años</p>
        <p class="block2-item-text block2-item-text_border">hasta el 95% sufre inflamación de la próstata</p>
        <p class="block2-item-text">Consecuencia: impotencia en el 80% de los casos</p>
      </li>
    </ul>
    <div class="block2-bottom">
      <h4 class="title" style="font-size:1.3rem">Combatir la disfunción eréctil sin tratar la próstata es un esfuerzo estéril.</h4>
      <p>Al normalizar el tamaño de la glándula y eliminar la inflamación, la potencia suele restablecerse por sí sola en la mayoría de los casos. Atacar la causa es la estrategia más eficaz y duradera.</p>
    </div>
  </div>
</section>

<section class="block3">
  <div class="container">
    <h2 class="title center">La fórmula natural de <span class="active-color">{BRAND}</span> ayuda con estos síntomas</h2>
    <div class="block3-main">
      <ul class="block3-list">
        <li class="block3-item"><span class="list-title">Falta</span> de deseo sexual</li>
        <li class="block3-item"><span class="list-title">Erección débil</span> o ausente</li>
        <li class="block3-item"><span class="list-title">Eyaculación precoz</span></li>
        <li class="block3-item"><span class="list-title">Retraso</span> en la respuesta eréctil tras la estimulación</li>
        <li class="block3-item"><span class="list-title">Pérdida de energía</span> para una segunda relación</li>
      </ul>
      <div class="block3-center">💊</div>
      <ul class="block3-list">
        <li class="block3-item"><span class="list-title">Dolor o molestias</span> en la zona perineal, testicular e inguinal</li>
        <li class="block3-item"><span class="list-title">Ardor</span> al orinar</li>
        <li class="block3-item"><span class="list-title">Molestias</span> durante y después de la eyaculación</li>
        <li class="block3-item"><span class="list-title">Sensación de vaciado incompleto</span> de la vejiga</li>
        <li class="block3-item"><span class="list-title">Necesidad frecuente</span> de orinar, más de una vez cada dos horas</li>
        <li class="block3-item"><span class="list-title">Nocturia</span> (despertares nocturnos para orinar)</li>
      </ul>
    </div>
    <div class="center"><a href="#pedido" class="btn">Pedir con descuento</a></div>
  </div>
</section>

<section class="block4">
  <div class="container">
    <h2 class="title center">¿Qué es la inflamación de la próstata y cómo impacta tu vida?</h2>
    <p class="center" style="max-width:820px;margin:0 auto 1rem">La prostatitis no se limita a molestias uretrales: la glándula inflamada libera toxinas en la linfa y genera intoxicación progresiva. Esto se traduce en cansancio, bajo estado de ánimo, menor rendimiento y mayor susceptibilidad a otras enfermedades.</p>
    <div class="block4-main">
      <div class="block4-card healthy">
        <div class="block4-card-icon">💚</div>
        <h3>Glándula sana</h3>
        <p class="muted">Tamaño normal, flujo urinario correcto, producción hormonal equilibrada y función sexual estable.</p>
      </div>
      <div class="block4-card inflamed">
        <div class="block4-card-icon">🔥</div>
        <h3>Glándula inflamada</h3>
        <p class="muted">Aumento de tamaño, compresión uretral, dolor, problemas urinarios y disminución de la libido.</p>
      </div>
    </div>
    <div class="block4-bottom">
      <div class="block4-bottom-flex">
        <div>Con la próstata inflamada, mantener una erección firme se vuelve complicado. La dieta, el ejercicio o los suplementos de testosterona tendrán solo un efecto pasajero si la raíz del problema no se resuelve.</div>
        <div>Mientras la inflamación persista, la mayor parte de los esfuerzos y remedios para la potencia resultan ineficaces. Tratar la causa es la única vía para obtener resultados estables y duraderos.</div>
      </div>
      <h3 class="title" style="font-size:1.3rem">Recupera la salud masculina y siéntete renovado con un enfoque natural.</h3>
      <a href="#pedido" class="btn">¡Empieza tu tratamiento hoy!</a>
    </div>
  </div>
</section>

<section class="block5">
  <div class="container">
    <h2 class="title center">Lo que dicen quienes ya probaron <span class="active-color">{BRAND}</span></h2>
    <div class="block5-main">
      <div class="testimonial">
        <div class="testimonial-head">
          <div class="testimonial-avatar">M</div>
          <div>
            <p class="testimonial-name">Martín, 42 años</p>
            <p class="testimonial-meta">Prostatitis crónica</p>
          </div>
        </div>
        <p>Durante un año tuve fatiga constante y pérdida del deseo sexual. Probé vitaminas y antibióticos, pero los resultados fueron temporales. Con {BRAND} noté mejoras en un mes: desaparecieron las molestias al orinar y recuperé mi energía y mi vida en pareja.</p>
      </div>
      <div class="testimonial">
        <div class="testimonial-head">
          <div class="testimonial-avatar">R</div>
          <div>
            <p class="testimonial-name">Roberto, 56 años</p>
            <p class="testimonial-meta">Hiperplasia prostática benigna</p>
          </div>
        </div>
        <p>Me despertaba tres o cuatro veces cada noche para orinar. Después de seis semanas tomando {BRAND} duermo de corrido y el chorro urinario es mucho más firme. Mi urólogo confirmó la mejoría en los controles.</p>
      </div>
      <div class="testimonial">
        <div class="testimonial-head">
          <div class="testimonial-avatar">J</div>
          <div>
            <p class="testimonial-name">Javier, 38 años</p>
            <p class="testimonial-meta">Molestias urinarias recurrentes</p>
          </div>
        </div>
        <p>Siempre preferí opciones naturales antes de tomar fármacos. {BRAND} me dio justo lo que buscaba: ingredientes herbales, sin efectos secundarios y con resultados reales en pocas semanas. Ya lo recomendé a mis amigos.</p>
      </div>
    </div>
  </div>
</section>

<section class="block6">
  <div class="container">
    <h2 class="title center">Composición natural con respaldo botánico</h2>
    <p class="center muted">Cada cápsula combina extractos vegetales estandarizados y micronutrientes clave.</p>
    <div class="compo-grid">
      <div class="compo-card"><div class="compo-icon">🌴</div><h3>Palma enana americana</h3><p>Reduce la inflamación y modula la enzima 5-alfa reductasa.</p></div>
      <div class="compo-card"><div class="compo-icon">🌿</div><h3>Ortiga mayor</h3><p>Favorece el flujo urinario y alivia las molestias obstructivas.</p></div>
      <div class="compo-card"><div class="compo-icon">🎃</div><h3>Semilla de calabaza</h3><p>Protege el tejido prostático y mejora la función vesical.</p></div>
      <div class="compo-card"><div class="compo-icon">🍅</div><h3>Licopeno</h3><p>Antioxidante natural que combate el estrés oxidativo celular.</p></div>
      <div class="compo-card"><div class="compo-icon">⚡</div><h3>Zinc</h3><p>Mineral esencial para la producción hormonal y la potencia.</p></div>
      <div class="compo-card"><div class="compo-icon">🛡️</div><h3>Selenio y vitamina E</h3><p>Escudo antioxidante y apoyo a la salud del sistema urinario.</p></div>
    </div>
  </div>
</section>

<section class="order" id="pedido">
  <div class="container order-grid">
    <div class="price-box">
      <h2 class="title" style="color:#fff">Pide {BRAND} ahora con 50% de descuento</h2>
      <p>Envío a todo el país · Pago contra entrega disponible · Garantía de autenticidad del fabricante.</p>
      <p><span class="price-old">$1380</span></p>
      <p><span class="price-new">$690 MXN</span></p>
      <p class="muted" style="color:#e6fff5">Oferta por tiempo limitado mientras dure el stock.</p>
    </div>
    <form class="order-form" action="/gracias.html" method="get" onsubmit="return validateOrder(this)">
      <h3 style="margin-top:0">Completa tus datos</h3>
      <label for="name">Nombre completo</label>
      <input type="text" id="name" name="name" required minlength="2" placeholder="Tu nombre">
      <label for="phone">Teléfono</label>
      <input type="tel" id="phone" name="phone" required pattern="[0-9 +()-]{{7,20}}" placeholder="Ej. 55 1234 5678">
      <label for="qty">Presentación</label>
      <select id="qty" name="qty">
        <option value="1">1 frasco - $690</option>
        <option value="2">2 frascos - $1240 (ahorra 10%)</option>
        <option value="3">3 frascos - $1720 (ahorra 17%)</option>
      </select>
      <button type="submit" class="btn">Enviar pedido</button>
      <p class="muted" style="font-size:.8rem;margin:.8rem 0 0">Al enviar aceptas que te contactemos para confirmar los datos del envío.</p>
    </form>
  </div>
</section>

<section class="faq">
  <div class="container" style="max-width:820px">
    <h2 class="title center">Preguntas frecuentes</h2>
    <details><summary>¿Cómo se toma {BRAND}?</summary><p>La dosis habitual es 1 a 2 cápsulas al día con las comidas principales, durante 4 a 8 semanas. Consulta las indicaciones del envase y ajusta con tu profesional de la salud.</p></details>
    <details><summary>¿Tiene efectos secundarios?</summary><p>Al ser una fórmula botánica, la tolerancia es muy buena. En casos aislados pueden presentarse molestias digestivas leves que se corrigen tomando el producto con alimentos.</p></details>
    <details><summary>¿Dónde se fabrica?</summary><p>{BRAND} se produce en instalaciones certificadas que cumplen con buenas prácticas de manufactura y control de calidad.</p></details>
    <details><summary>¿Cuánto tarda el envío?</summary><p>Entre 2 y 5 días hábiles según tu localidad. El equipo de atención al cliente te contactará para confirmar el pedido y dirección.</p></details>
  </div>
</section>

<section class="seo-cluster">
  <div class="container">
    <h2 class="title center">Guías completas sobre salud prostática</h2>
    <ul>{seo_links}</ul>
  </div>
</section>

<footer class="site">
  <div class="container">
    <p>© {YEAR} {BRAND} · Información con fines educativos · Consulta siempre a un profesional de la salud.</p>
    <p><a href="/sitemap.xml">Sitemap</a> · <a href="/robots.txt">robots.txt</a></p>
  </div>
</footer>
<script>
function validateOrder(f){{
  if(!f.name.value.trim()){{alert('Introduce tu nombre correctamente');return false;}}
  if(!/^[0-9 +()-]{{7,20}}$/.test(f.phone.value)){{alert('Teléfono no válido');return false;}}
  return true;
}}
</script>
</body></html>"""


def build_sitemap():
    urls = [f"{SITE_URL}/"] + [f"{SITE_URL}/{p['slug']}.html" for p in PAGES]
    today = datetime.date.today().isoformat()
    items = "".join(
        f"<url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>{'1.0' if i==0 else '0.8'}</priority></url>"
        for i, u in enumerate(urls)
    )
    return f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>'


def build_robots():
    return f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n"


def main():
    out = pathlib.Path(__file__).parent
    (out / "assets").mkdir(exist_ok=True)
    # CSS is hand-maintained at assets/style.css — do not overwrite from generator.
    (out / "index.html").write_text(build_home(), encoding="utf-8")
    for p in PAGES:
        (out / f"{p['slug']}.html").write_text(build_page(p), encoding="utf-8")
    (out / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    (out / "robots.txt").write_text(build_robots(), encoding="utf-8")
    # char count report
    for p in PAGES:
        text = p["intro"] + " " + " ".join(s + " " + t for s, t in p["body"])
        print(f"{p['slug']}: {len(text)} chars")


if __name__ == "__main__":
    main()
