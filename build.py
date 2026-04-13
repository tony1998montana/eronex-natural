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
<header>
  <div class="wrap">
    <a href="/" class="logo"><strong>{BRAND}</strong> · Salud prostática natural</a>
    <a href="/" class="cta" style="padding:.5rem 1rem;font-size:.9rem">Inicio</a>
  </div>
</header>
<nav class="main" aria-label="Navegación principal"><ul>{nav}</ul></nav>
<main><div class="inner">
{body_html}
<aside class="related"><strong>Sigue leyendo:</strong><ul>{rel_html}</ul></aside>
</div></main>
<footer>
  © {YEAR} {BRAND} · Información con fines educativos · Consulta siempre a un profesional de la salud · <a href="/sitemap.xml">Sitemap</a>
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
    cards = "".join(
        f'<a class="card" href="/{p["slug"]}.html"><h3>{p["h1"]}</h3><p>{p["desc"][:120]}…</p></a>'
        for p in PAGES
    )
    body = f"""
<div class="hero">
  <h1>{BRAND}: cuida tu próstata de forma natural</h1>
  <p>Suplemento naturista formulado para mejorar el flujo urinario, reducir la inflamación prostática y devolverte noches de descanso sin interrupciones.</p>
  <a class="cta" href="/eronex-para-que-sirve.html">Descubre para qué sirve Eronex</a>
</div>
<h2>¿Qué es {BRAND}?</h2>
<p>{BRAND} es un suplemento natural diseñado para hombres que buscan una solución integral frente a los problemas urinarios asociados al agrandamiento de la próstata. Su fórmula combina palma enana americana, ortiga, semillas de calabaza, licopeno, zinc y selenio, ingredientes con décadas de respaldo científico en salud urinaria masculina.</p>
<h2>Principales beneficios</h2>
<ul>
<li>Reduce la necesidad de orinar muchas veces en la noche.</li>
<li>Mejora el flujo urinario y disminuye el goteo después de orinar.</li>
<li>Aporta antioxidantes que protegen el tejido prostático.</li>
<li>Fórmula naturista, bien tolerada y sin efectos secundarios relevantes.</li>
</ul>
<h2>Explora nuestras guías</h2>
<div class="grid">{cards}</div>
<h2>Recomendado para</h2>
<p>Hombres mayores de 40 años con síntomas urinarios leves o moderados, personas con antecedentes familiares de problemas prostáticos, y quienes buscan un tratamiento natural para la próstata seguro y eficaz. Si presentas síntomas severos, consulta con un urólogo antes de iniciar cualquier suplementación.</p>
<p><a class="cta" href="/tratamiento-natural-prostata.html">Guía de tratamiento natural</a></p>
"""
    canonical = f"{SITE_URL}/"
    schema = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"WebSite","name":"{BRAND}","url":"{canonical}","inLanguage":"es"}}
</script>"""
    return layout(
        f"{BRAND} - Suplemento natural para la próstata y salud urinaria",
        f"{BRAND} es un suplemento naturista que mejora el flujo urinario, alivia síntomas prostáticos y apoya la salud urinaria masculina. Descubre cómo funciona.",
        "",
        body,
        canonical,
        schema,
    )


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
    (out / "assets" / "style.css").write_text(CSS, encoding="utf-8")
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
