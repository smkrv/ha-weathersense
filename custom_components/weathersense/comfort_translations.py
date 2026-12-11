"""
Localized comfort descriptions and explanations for HA WeatherSense.

@license: PolyForm Noncommercial 1.0.0
@author: SMKRV
@github: https://github.com/smkrv/ha-weathersense
@source: https://github.com/smkrv/ha-weathersense
"""
from __future__ import annotations

from .const import (
    COMFORT_EXTREME_COLD, COMFORT_VERY_COLD, COMFORT_COLD,
    COMFORT_COOL, COMFORT_SLIGHTLY_COOL, COMFORT_COMFORTABLE,
    COMFORT_SLIGHTLY_WARM, COMFORT_WARM, COMFORT_HOT,
    COMFORT_VERY_HOT, COMFORT_EXTREME_HOT,
)

COMFORT_DESCRIPTIONS_I18N = {
    "en": {
        COMFORT_EXTREME_COLD: "Extreme Cold Stress",
        COMFORT_VERY_COLD: "Very Strong Cold Stress",
        COMFORT_COLD: "Strong Cold Stress",
        COMFORT_COOL: "Moderate Cold Stress",
        COMFORT_SLIGHTLY_COOL: "Slight Cold Stress",
        COMFORT_COMFORTABLE: "No Thermal Stress (Comfort)",
        COMFORT_SLIGHTLY_WARM: "Slight Heat Stress",
        COMFORT_WARM: "Moderate Heat Stress",
        COMFORT_HOT: "Strong Heat Stress",
        COMFORT_VERY_HOT: "Very Strong Heat Stress",
        COMFORT_EXTREME_HOT: "Extreme Heat Stress",
    },
    "ru": {
        COMFORT_EXTREME_COLD: "Экстремальный холодовой стресс",
        COMFORT_VERY_COLD: "Очень сильный холодовой стресс",
        COMFORT_COLD: "Сильный холодовой стресс",
        COMFORT_COOL: "Умеренный холодовой стресс",
        COMFORT_SLIGHTLY_COOL: "Лёгкий холодовой стресс",
        COMFORT_COMFORTABLE: "Термический комфорт",
        COMFORT_SLIGHTLY_WARM: "Лёгкий тепловой стресс",
        COMFORT_WARM: "Умеренный тепловой стресс",
        COMFORT_HOT: "Сильный тепловой стресс",
        COMFORT_VERY_HOT: "Очень сильный тепловой стресс",
        COMFORT_EXTREME_HOT: "Экстремальный тепловой стресс",
    },
    "de": {
        COMFORT_EXTREME_COLD: "Extremer Kältestress",
        COMFORT_VERY_COLD: "Sehr starker Kältestress",
        COMFORT_COLD: "Starker Kältestress",
        COMFORT_COOL: "Mäßiger Kältestress",
        COMFORT_SLIGHTLY_COOL: "Leichter Kältestress",
        COMFORT_COMFORTABLE: "Kein thermischer Stress (Komfort)",
        COMFORT_SLIGHTLY_WARM: "Leichter Hitzestress",
        COMFORT_WARM: "Mäßiger Hitzestress",
        COMFORT_HOT: "Starker Hitzestress",
        COMFORT_VERY_HOT: "Sehr starker Hitzestress",
        COMFORT_EXTREME_HOT: "Extremer Hitzestress",
    },
    "es": {
        COMFORT_EXTREME_COLD: "Estrés por frío extremo",
        COMFORT_VERY_COLD: "Estrés por frío muy fuerte",
        COMFORT_COLD: "Estrés por frío fuerte",
        COMFORT_COOL: "Estrés por frío moderado",
        COMFORT_SLIGHTLY_COOL: "Estrés por frío leve",
        COMFORT_COMFORTABLE: "Sin estrés térmico (confort)",
        COMFORT_SLIGHTLY_WARM: "Estrés por calor leve",
        COMFORT_WARM: "Estrés por calor moderado",
        COMFORT_HOT: "Estrés por calor fuerte",
        COMFORT_VERY_HOT: "Estrés por calor muy fuerte",
        COMFORT_EXTREME_HOT: "Estrés por calor extremo",
    },
    "hi": {
        COMFORT_EXTREME_COLD: "अत्यधिक शीत तनाव",
        COMFORT_VERY_COLD: "बहुत तीव्र शीत तनाव",
        COMFORT_COLD: "तीव्र शीत तनाव",
        COMFORT_COOL: "मध्यम शीत तनाव",
        COMFORT_SLIGHTLY_COOL: "हल्का शीत तनाव",
        COMFORT_COMFORTABLE: "कोई तापीय तनाव नहीं (आराम)",
        COMFORT_SLIGHTLY_WARM: "हल्का ऊष्मा तनाव",
        COMFORT_WARM: "मध्यम ऊष्मा तनाव",
        COMFORT_HOT: "तीव्र ऊष्मा तनाव",
        COMFORT_VERY_HOT: "बहुत तीव्र ऊष्मा तनाव",
        COMFORT_EXTREME_HOT: "अत्यधिक ऊष्मा तनाव",
    },
    "zh-CN": {
        COMFORT_EXTREME_COLD: "极端寒冷压力",
        COMFORT_VERY_COLD: "非常强烈的寒冷压力",
        COMFORT_COLD: "强烈寒冷压力",
        COMFORT_COOL: "中等寒冷压力",
        COMFORT_SLIGHTLY_COOL: "轻微寒冷压力",
        COMFORT_COMFORTABLE: "无热应力（舒适）",
        COMFORT_SLIGHTLY_WARM: "轻微热应力",
        COMFORT_WARM: "中等热应力",
        COMFORT_HOT: "强烈热应力",
        COMFORT_VERY_HOT: "非常强烈的热应力",
        COMFORT_EXTREME_HOT: "极端热应力",
    },
    "cs": {
        COMFORT_EXTREME_COLD: "Extrémní chladový stres",
        COMFORT_VERY_COLD: "Velmi silný chladový stres",
        COMFORT_COLD: "Silný chladový stres",
        COMFORT_COOL: "Mírný chladový stres",
        COMFORT_SLIGHTLY_COOL: "Lehký chladový stres",
        COMFORT_COMFORTABLE: "Žádný tepelný stres (komfort)",
        COMFORT_SLIGHTLY_WARM: "Lehký tepelný stres",
        COMFORT_WARM: "Mírný tepelný stres",
        COMFORT_HOT: "Silný tepelný stres",
        COMFORT_VERY_HOT: "Velmi silný tepelný stres",
        COMFORT_EXTREME_HOT: "Extrémní tepelný stres",
    },
}

COMFORT_EXPLANATIONS_I18N = {
    "en": {
        COMFORT_EXTREME_COLD: "Extreme risk: frostbite possible in less than 5 minutes",
        COMFORT_VERY_COLD: "High risk: frostbite possible in 5-10 minutes",
        COMFORT_COLD: "Warning: frostbite possible in 10-30 minutes",
        COMFORT_COOL: "Caution: prolonged exposure may cause discomfort",
        COMFORT_SLIGHTLY_COOL: "Slightly cool: light discomfort for sensitive individuals",
        COMFORT_COMFORTABLE: "Optimal thermal conditions: most people feel comfortable",
        COMFORT_SLIGHTLY_WARM: "Slightly warm: light discomfort for sensitive individuals",
        COMFORT_WARM: "Caution: fatigue possible with prolonged exposure",
        COMFORT_HOT: "Extreme caution: heat exhaustion possible",
        COMFORT_VERY_HOT: "Danger: heat cramps and exhaustion likely",
        COMFORT_EXTREME_HOT: "Extreme danger: heat stroke imminent",
    },
    "ru": {
        COMFORT_EXTREME_COLD: "Крайняя опасность: обморожение возможно менее чем за 5 минут",
        COMFORT_VERY_COLD: "Высокий риск: обморожение возможно за 5-10 минут",
        COMFORT_COLD: "Предупреждение: обморожение возможно за 10-30 минут",
        COMFORT_COOL: "Осторожность: длительное пребывание может вызвать дискомфорт",
        COMFORT_SLIGHTLY_COOL: "Слегка прохладно: лёгкий дискомфорт для чувствительных людей",
        COMFORT_COMFORTABLE: "Оптимальные условия: большинство людей чувствуют себя комфортно",
        COMFORT_SLIGHTLY_WARM: "Слегка тепло: лёгкий дискомфорт для чувствительных людей",
        COMFORT_WARM: "Осторожность: возможна усталость при длительном пребывании",
        COMFORT_HOT: "Повышенная осторожность: возможно тепловое истощение",
        COMFORT_VERY_HOT: "Опасность: вероятны тепловые судороги и истощение",
        COMFORT_EXTREME_HOT: "Крайняя опасность: тепловой удар неизбежен",
    },
    "de": {
        COMFORT_EXTREME_COLD: "Extremes Risiko: Erfrierungen in weniger als 5 Minuten möglich",
        COMFORT_VERY_COLD: "Hohes Risiko: Erfrierungen in 5-10 Minuten möglich",
        COMFORT_COLD: "Warnung: Erfrierungen in 10-30 Minuten möglich",
        COMFORT_COOL: "Vorsicht: Längerer Aufenthalt kann Unbehagen verursachen",
        COMFORT_SLIGHTLY_COOL: "Leicht kühl: leichtes Unbehagen für empfindliche Personen",
        COMFORT_COMFORTABLE: "Optimale Bedingungen: die meisten Menschen fühlen sich wohl",
        COMFORT_SLIGHTLY_WARM: "Leicht warm: leichtes Unbehagen für empfindliche Personen",
        COMFORT_WARM: "Vorsicht: Ermüdung bei längerem Aufenthalt möglich",
        COMFORT_HOT: "Erhöhte Vorsicht: Hitzeerschöpfung möglich",
        COMFORT_VERY_HOT: "Gefahr: Hitzekrämpfe und Erschöpfung wahrscheinlich",
        COMFORT_EXTREME_HOT: "Extreme Gefahr: Hitzschlag droht",
    },
    "es": {
        COMFORT_EXTREME_COLD: "Riesgo extremo: congelación posible en menos de 5 minutos",
        COMFORT_VERY_COLD: "Riesgo alto: congelación posible en 5-10 minutos",
        COMFORT_COLD: "Advertencia: congelación posible en 10-30 minutos",
        COMFORT_COOL: "Precaución: la exposición prolongada puede causar malestar",
        COMFORT_SLIGHTLY_COOL: "Ligeramente fresco: malestar leve para personas sensibles",
        COMFORT_COMFORTABLE: "Condiciones óptimas: la mayoría se siente cómoda",
        COMFORT_SLIGHTLY_WARM: "Ligeramente cálido: malestar leve para personas sensibles",
        COMFORT_WARM: "Precaución: fatiga posible con exposición prolongada",
        COMFORT_HOT: "Precaución extrema: posible agotamiento por calor",
        COMFORT_VERY_HOT: "Peligro: calambres y agotamiento por calor probables",
        COMFORT_EXTREME_HOT: "Peligro extremo: golpe de calor inminente",
    },
    "hi": {
        COMFORT_EXTREME_COLD: "अत्यधिक जोखिम: 5 मिनट से कम में शीतदंश संभव",
        COMFORT_VERY_COLD: "उच्च जोखिम: 5-10 मिनट में शीतदंश संभव",
        COMFORT_COLD: "चेतावनी: 10-30 मिनट में शीतदंश संभव",
        COMFORT_COOL: "सावधानी: लंबे समय तक रहने से असुविधा हो सकती है",
        COMFORT_SLIGHTLY_COOL: "थोड़ा ठंडा: संवेदनशील व्यक्तियों के लिए हल्की असुविधा",
        COMFORT_COMFORTABLE: "इष्टतम स्थिति: अधिकांश लोग सहज महसूस करते हैं",
        COMFORT_SLIGHTLY_WARM: "थोड़ा गर्म: संवेदनशील व्यक्तियों के लिए हल्की असुविधा",
        COMFORT_WARM: "सावधानी: लंबे समय तक रहने से थकान संभव",
        COMFORT_HOT: "अत्यधिक सावधानी: गर्मी से थकावट संभव",
        COMFORT_VERY_HOT: "खतरा: गर्मी से ऐंठन और थकावट की संभावना",
        COMFORT_EXTREME_HOT: "अत्यधिक खतरा: लू लगना अवश्यंभावी",
    },
    "zh-CN": {
        COMFORT_EXTREME_COLD: "极端风险：5分钟内可能冻伤",
        COMFORT_VERY_COLD: "高风险：5-10分钟内可能冻伤",
        COMFORT_COLD: "警告：10-30分钟内可能冻伤",
        COMFORT_COOL: "注意：长时间暴露可能引起不适",
        COMFORT_SLIGHTLY_COOL: "稍凉：敏感人群可能轻微不适",
        COMFORT_COMFORTABLE: "最佳热舒适条件：大多数人感觉舒适",
        COMFORT_SLIGHTLY_WARM: "稍暖：敏感人群可能轻微不适",
        COMFORT_WARM: "注意：长时间暴露可能导致疲劳",
        COMFORT_HOT: "高度注意：可能中暑",
        COMFORT_VERY_HOT: "危险：很可能出现热痉挛和热衰竭",
        COMFORT_EXTREME_HOT: "极端危险：热射病即将发生",
    },
    "cs": {
        COMFORT_EXTREME_COLD: "Extrémní riziko: omrzliny možné za méně než 5 minut",
        COMFORT_VERY_COLD: "Vysoké riziko: omrzliny možné za 5-10 minut",
        COMFORT_COLD: "Varování: omrzliny možné za 10-30 minut",
        COMFORT_COOL: "Opatrnost: delší pobyt může způsobit nepohodlí",
        COMFORT_SLIGHTLY_COOL: "Mírně chladné: lehké nepohodlí pro citlivé osoby",
        COMFORT_COMFORTABLE: "Optimální podmínky: většina lidí se cítí příjemně",
        COMFORT_SLIGHTLY_WARM: "Mírně teplé: lehké nepohodlí pro citlivé osoby",
        COMFORT_WARM: "Opatrnost: únava možná při delším pobytu",
        COMFORT_HOT: "Zvýšená opatrnost: možné vyčerpání z horka",
        COMFORT_VERY_HOT: "Nebezpečí: pravděpodobné křeče a vyčerpání z horka",
        COMFORT_EXTREME_HOT: "Extrémní nebezpečí: hrozí úpal",
    },
}


COMFORT_LEVEL_I18N = {
    "en": {
        COMFORT_EXTREME_COLD: "Extreme Cold",
        COMFORT_VERY_COLD: "Very Cold",
        COMFORT_COLD: "Cold",
        COMFORT_COOL: "Cool",
        COMFORT_SLIGHTLY_COOL: "Slightly Cool",
        COMFORT_COMFORTABLE: "Comfortable",
        COMFORT_SLIGHTLY_WARM: "Slightly Warm",
        COMFORT_WARM: "Warm",
        COMFORT_HOT: "Hot",
        COMFORT_VERY_HOT: "Very Hot",
        COMFORT_EXTREME_HOT: "Extreme Hot",
    },
    "ru": {
        COMFORT_EXTREME_COLD: "Экстремальный холод",
        COMFORT_VERY_COLD: "Очень холодно",
        COMFORT_COLD: "Холодно",
        COMFORT_COOL: "Прохладно",
        COMFORT_SLIGHTLY_COOL: "Слегка прохладно",
        COMFORT_COMFORTABLE: "Комфортно",
        COMFORT_SLIGHTLY_WARM: "Слегка тепло",
        COMFORT_WARM: "Тепло",
        COMFORT_HOT: "Жарко",
        COMFORT_VERY_HOT: "Очень жарко",
        COMFORT_EXTREME_HOT: "Экстремальная жара",
    },
    "de": {
        COMFORT_EXTREME_COLD: "Extrem kalt",
        COMFORT_VERY_COLD: "Sehr kalt",
        COMFORT_COLD: "Kalt",
        COMFORT_COOL: "Kühl",
        COMFORT_SLIGHTLY_COOL: "Leicht kühl",
        COMFORT_COMFORTABLE: "Komfortabel",
        COMFORT_SLIGHTLY_WARM: "Leicht warm",
        COMFORT_WARM: "Warm",
        COMFORT_HOT: "Heiß",
        COMFORT_VERY_HOT: "Sehr heiß",
        COMFORT_EXTREME_HOT: "Extrem heiß",
    },
    "es": {
        COMFORT_EXTREME_COLD: "Frío extremo",
        COMFORT_VERY_COLD: "Mucho frío",
        COMFORT_COLD: "Frío",
        COMFORT_COOL: "Fresco",
        COMFORT_SLIGHTLY_COOL: "Ligeramente fresco",
        COMFORT_COMFORTABLE: "Confortable",
        COMFORT_SLIGHTLY_WARM: "Ligeramente cálido",
        COMFORT_WARM: "Cálido",
        COMFORT_HOT: "Caluroso",
        COMFORT_VERY_HOT: "Muy caluroso",
        COMFORT_EXTREME_HOT: "Calor extremo",
    },
    "hi": {
        COMFORT_EXTREME_COLD: "अत्यधिक ठंड",
        COMFORT_VERY_COLD: "बहुत ठंड",
        COMFORT_COLD: "ठंड",
        COMFORT_COOL: "शीतल",
        COMFORT_SLIGHTLY_COOL: "थोड़ा ठंडा",
        COMFORT_COMFORTABLE: "आरामदायक",
        COMFORT_SLIGHTLY_WARM: "थोड़ा गर्म",
        COMFORT_WARM: "गर्म",
        COMFORT_HOT: "तपन",
        COMFORT_VERY_HOT: "बहुत गर्म",
        COMFORT_EXTREME_HOT: "अत्यधिक गर्मी",
    },
    "zh-CN": {
        COMFORT_EXTREME_COLD: "极端寒冷",
        COMFORT_VERY_COLD: "非常寒冷",
        COMFORT_COLD: "寒冷",
        COMFORT_COOL: "凉爽",
        COMFORT_SLIGHTLY_COOL: "微凉",
        COMFORT_COMFORTABLE: "舒适",
        COMFORT_SLIGHTLY_WARM: "微暖",
        COMFORT_WARM: "温暖",
        COMFORT_HOT: "炎热",
        COMFORT_VERY_HOT: "非常炎热",
        COMFORT_EXTREME_HOT: "极端炎热",
    },
    "cs": {
        COMFORT_EXTREME_COLD: "Extrémní zima",
        COMFORT_VERY_COLD: "Velmi chladno",
        COMFORT_COLD: "Chladno",
        COMFORT_COOL: "Svěže",
        COMFORT_SLIGHTLY_COOL: "Mírně chladné",
        COMFORT_COMFORTABLE: "Příjemně",
        COMFORT_SLIGHTLY_WARM: "Mírně teplo",
        COMFORT_WARM: "Teplo",
        COMFORT_HOT: "Horko",
        COMFORT_VERY_HOT: "Velmi horko",
        COMFORT_EXTREME_HOT: "Extrémní horko",
    },
}

CALCULATION_METHOD_I18N = {
    "en": {
        "Heat Index": "Heat Index",
        "Wind Chill": "Wind Chill",
        "Steadman Apparent Temperature": "Steadman Apparent Temperature",
        "Indoor Comfort Model": "Indoor Comfort Model",
    },
    "ru": {
        "Heat Index": "Индекс жары",
        "Wind Chill": "Охлаждение ветром",
        "Steadman Apparent Temperature": "Кажущаяся температура по Стедману",
        "Indoor Comfort Model": "Модель комфорта в помещении",
    },
    "de": {
        "Heat Index": "Hitzeindex",
        "Wind Chill": "Windkühle",
        "Steadman Apparent Temperature": "Gefühlte Temperatur nach Steadman",
        "Indoor Comfort Model": "Innenraum-Komfortmodell",
    },
    "es": {
        "Heat Index": "Índice de calor",
        "Wind Chill": "Sensación térmica por viento",
        "Steadman Apparent Temperature": "Temperatura aparente de Steadman",
        "Indoor Comfort Model": "Modelo de confort interior",
    },
    "hi": {
        "Heat Index": "ताप सूचकांक",
        "Wind Chill": "पवन शीतलता",
        "Steadman Apparent Temperature": "स्टेडमैन अनुभूत तापमान",
        "Indoor Comfort Model": "इनडोर आराम मॉडल",
    },
    "zh-CN": {
        "Heat Index": "酷热指数",
        "Wind Chill": "风寒指数",
        "Steadman Apparent Temperature": "斯特德曼体感温度",
        "Indoor Comfort Model": "室内舒适模型",
    },
    "cs": {
        "Heat Index": "Index horka",
        "Wind Chill": "Pocitový chlad",
        "Steadman Apparent Temperature": "Zdánlivá teplota dle Steadmana",
        "Indoor Comfort Model": "Model vnitřního komfortu",
    },
}


INDOOR_COMFORT_DESCRIPTIONS_I18N = {
    "en": {
        COMFORT_COLD: "Cold Indoors",
        COMFORT_COOL: "Cool Indoors",
        COMFORT_SLIGHTLY_COOL: "Slightly Cool Indoors",
        COMFORT_COMFORTABLE: "Comfortable Indoors",
        COMFORT_SLIGHTLY_WARM: "Slightly Warm Indoors",
        COMFORT_WARM: "Warm Indoors",
        COMFORT_HOT: "Hot Indoors",
    },
    "ru": {
        COMFORT_COLD: "Холодно в помещении",
        COMFORT_COOL: "Прохладно в помещении",
        COMFORT_SLIGHTLY_COOL: "Слегка прохладно в помещении",
        COMFORT_COMFORTABLE: "Комфортно в помещении",
        COMFORT_SLIGHTLY_WARM: "Слегка тепло в помещении",
        COMFORT_WARM: "Тепло в помещении",
        COMFORT_HOT: "Жарко в помещении",
    },
    "de": {
        COMFORT_COLD: "Kalt (Innenraum)",
        COMFORT_COOL: "Kühl (Innenraum)",
        COMFORT_SLIGHTLY_COOL: "Leicht kühl (Innenraum)",
        COMFORT_COMFORTABLE: "Angenehmes Raumklima",
        COMFORT_SLIGHTLY_WARM: "Leicht warm (Innenraum)",
        COMFORT_WARM: "Warm (Innenraum)",
        COMFORT_HOT: "Heiß (Innenraum)",
    },
    "es": {
        COMFORT_COLD: "Frío en interiores",
        COMFORT_COOL: "Fresco en interiores",
        COMFORT_SLIGHTLY_COOL: "Ligeramente fresco en interiores",
        COMFORT_COMFORTABLE: "Confortable en interiores",
        COMFORT_SLIGHTLY_WARM: "Ligeramente cálido en interiores",
        COMFORT_WARM: "Cálido en interiores",
        COMFORT_HOT: "Caluroso en interiores",
    },
    "hi": {
        COMFORT_COLD: "कमरे में ठंड",
        COMFORT_COOL: "कमरे में हल्की ठंड",
        COMFORT_SLIGHTLY_COOL: "कमरे में थोड़ा ठंडा",
        COMFORT_COMFORTABLE: "कमरे में आरामदायक",
        COMFORT_SLIGHTLY_WARM: "कमरे में थोड़ा गर्म",
        COMFORT_WARM: "कमरे में गर्मी",
        COMFORT_HOT: "कमरे में अधिक गर्मी",
    },
    "zh-CN": {
        COMFORT_COLD: "室内偏冷",
        COMFORT_COOL: "室内较凉",
        COMFORT_SLIGHTLY_COOL: "室内微凉",
        COMFORT_COMFORTABLE: "室内舒适",
        COMFORT_SLIGHTLY_WARM: "室内微暖",
        COMFORT_WARM: "室内偏暖",
        COMFORT_HOT: "室内过热",
    },
    "cs": {
        COMFORT_COLD: "Chladno v místnosti",
        COMFORT_COOL: "Svěže v místnosti",
        COMFORT_SLIGHTLY_COOL: "Mírně chladno v místnosti",
        COMFORT_COMFORTABLE: "Příjemné vnitřní klima",
        COMFORT_SLIGHTLY_WARM: "Mírně teplo v místnosti",
        COMFORT_WARM: "Teplo v místnosti",
        COMFORT_HOT: "Horko v místnosti",
    },
}

INDOOR_COMFORT_EXPLANATIONS_I18N = {
    "en": {
        COMFORT_COLD: "Below indoor comfort range: consider increasing heating or wearing warmer clothing",
        COMFORT_COOL: "Below preferred indoor range: may feel chilly while sitting",
        COMFORT_SLIGHTLY_COOL: "Slightly cool indoors: comfortable for activity or sleep, cool when resting",
        COMFORT_COMFORTABLE: "Temperature and humidity are within the indoor comfort range",
        COMFORT_SLIGHTLY_WARM: "Slightly warm indoors: light ventilation may improve comfort",
        COMFORT_WARM: "Above indoor comfort range: consider ventilation or cooling",
        COMFORT_HOT: "Too warm for indoor comfort: cooling or ventilation recommended",
    },
    "ru": {
        COMFORT_COLD: "Ниже зоны комфорта: стоит усилить отопление или одеться теплее",
        COMFORT_COOL: "Ниже комфортного диапазона: в покое может быть прохладно",
        COMFORT_SLIGHTLY_COOL: "Слегка прохладно: подходит для активности или сна, прохладно в покое",
        COMFORT_COMFORTABLE: "Температура и влажность в пределах комфортного диапазона для помещения",
        COMFORT_SLIGHTLY_WARM: "Слегка тепло: лёгкое проветривание может повысить комфорт",
        COMFORT_WARM: "Выше зоны комфорта: стоит проветрить или включить охлаждение",
        COMFORT_HOT: "Слишком жарко для помещения: рекомендуется охлаждение или проветривание",
    },
    "de": {
        COMFORT_COLD: "Unter dem Komfortbereich: Heizung erhöhen oder wärmer anziehen",
        COMFORT_COOL: "Etwas unter dem Komfortbereich: im Sitzen möglicherweise kühl",
        COMFORT_SLIGHTLY_COOL: "Leicht kühl: angenehm bei Aktivität oder zum Schlafen, kühl in Ruhe",
        COMFORT_COMFORTABLE: "Temperatur und Luftfeuchtigkeit liegen im angenehmen Innenraumbereich",
        COMFORT_SLIGHTLY_WARM: "Leicht warm: kurzes Lüften kann den Komfort verbessern",
        COMFORT_WARM: "Über dem Komfortbereich: Lüften oder Kühlen empfohlen",
        COMFORT_HOT: "Zu warm für angenehmes Raumklima: Kühlung oder Lüften empfohlen",
    },
    "es": {
        COMFORT_COLD: "Por debajo del rango de confort interior: conviene subir la calefacción o abrigarse",
        COMFORT_COOL: "Algo por debajo del rango de confort: puede sentirse fresco en reposo",
        COMFORT_SLIGHTLY_COOL: "Ligeramente fresco: adecuado para actividad o descanso, fresco al estar quieto",
        COMFORT_COMFORTABLE: "Temperatura y humedad dentro del rango de confort interior",
        COMFORT_SLIGHTLY_WARM: "Ligeramente cálido: una ventilación ligera puede mejorar el confort",
        COMFORT_WARM: "Por encima del rango de confort: conviene ventilar o refrescar",
        COMFORT_HOT: "Demasiado cálido para interiores: se recomienda enfriar o ventilar",
    },
    "hi": {
        COMFORT_COLD: "कमरे के आरामदायक स्तर से कम: हीटिंग बढ़ाएं या गर्म कपड़े पहनें",
        COMFORT_COOL: "आरामदायक स्तर से थोड़ा नीचे: बैठने पर ठंड लग सकती है",
        COMFORT_SLIGHTLY_COOL: "हल्का ठंडा: काम या सोने के लिए ठीक, आराम करते समय थोड़ा ठंडा",
        COMFORT_COMFORTABLE: "तापमान और आर्द्रता कमरे के आरामदायक स्तर में हैं",
        COMFORT_SLIGHTLY_WARM: "हल्का गर्म: थोड़ा वेंटिलेशन आराम बढ़ा सकता है",
        COMFORT_WARM: "आरामदायक स्तर से ऊपर: वेंटिलेशन या कूलिंग पर विचार करें",
        COMFORT_HOT: "कमरे के लिए अधिक गर्म: कूलिंग या वेंटिलेशन की सलाह दी जाती है",
    },
    "zh-CN": {
        COMFORT_COLD: "低于室内舒适范围：建议调高暖气或添衣保暖",
        COMFORT_COOL: "略低于室内舒适范围：静坐时可能感觉偏凉",
        COMFORT_SLIGHTLY_COOL: "室内微凉：适合活动或睡眠，静坐时略凉",
        COMFORT_COMFORTABLE: "室内温湿度处于舒适范围内",
        COMFORT_SLIGHTLY_WARM: "室内微暖：适当通风可提升舒适度",
        COMFORT_WARM: "高于室内舒适范围：建议通风或降温",
        COMFORT_HOT: "室内偏热：建议开启降温或加强通风",
    },
    "cs": {
        COMFORT_COLD: "Pod zónou vnitřního komfortu: zvažte přitopení nebo teplejší oblečení",
        COMFORT_COOL: "Mírně pod komfortním rozsahem: při sezení může být chladno",
        COMFORT_SLIGHTLY_COOL: "Mírně chladno: vhodné pro aktivitu nebo spánek, chladnější v klidu",
        COMFORT_COMFORTABLE: "Teplota a vlhkost jsou v komfortním rozsahu pro interiér",
        COMFORT_SLIGHTLY_WARM: "Mírně teplo: lehké vyvětrání může zvýšit komfort",
        COMFORT_WARM: "Nad zónou vnitřního komfortu: zvažte větrání nebo chlazení",
        COMFORT_HOT: "Příliš teplo na vnitřní komfort: doporučuje se chlazení nebo větrání",
    },
}


# Language codes that do not resolve via exact/base/case-insensitive
# matching. Home Assistant reports Chinese as zh-Hans/zh-Hant (BCP-47
# script subtags), while the translation tables are keyed zh-CN.
_LANG_ALIASES = {
    "zh-hans": "zh-CN",
    "zh-hant": "zh-CN",  # best effort: only Simplified is shipped
    "zh": "zh-CN",
}


def _normalize_lang(language: str | None) -> str:
    """Normalize language code: zh-Hans -> zh-CN, en_US -> en, cs -> cs."""
    if not language:
        return "en"
    lang = language.replace("_", "-")
    if lang in COMFORT_DESCRIPTIONS_I18N:
        return lang
    lower = lang.lower()
    for key in COMFORT_DESCRIPTIONS_I18N:
        if key.lower() == lower:
            return key
    if lower in _LANG_ALIASES:
        return _LANG_ALIASES[lower]
    base = lower.split("-")[0]
    if base in COMFORT_DESCRIPTIONS_I18N:
        return base
    return _LANG_ALIASES.get(base, lang)


def get_comfort_level(comfort_level: str, language: str | None) -> str:
    """Get localized comfort level name, falling back to English."""
    lang = _normalize_lang(language)
    levels = COMFORT_LEVEL_I18N.get(lang, COMFORT_LEVEL_I18N["en"])
    return levels.get(comfort_level, comfort_level)


def get_comfort_description(
    comfort_level: str, language: str | None, is_outdoor: bool = True
) -> str:
    """Get localized comfort description, falling back to English."""
    lang = _normalize_lang(language)
    if not is_outdoor:
        indoor = INDOOR_COMFORT_DESCRIPTIONS_I18N.get(
            lang, INDOOR_COMFORT_DESCRIPTIONS_I18N["en"]
        )
        if comfort_level in indoor:
            return indoor[comfort_level]
    descriptions = COMFORT_DESCRIPTIONS_I18N.get(lang, COMFORT_DESCRIPTIONS_I18N["en"])
    return descriptions.get(comfort_level, "")


def get_comfort_explanation(
    comfort_level: str, language: str | None, is_outdoor: bool = True
) -> str:
    """Get localized comfort explanation, falling back to English."""
    lang = _normalize_lang(language)
    if not is_outdoor:
        indoor = INDOOR_COMFORT_EXPLANATIONS_I18N.get(
            lang, INDOOR_COMFORT_EXPLANATIONS_I18N["en"]
        )
        if comfort_level in indoor:
            return indoor[comfort_level]
    explanations = COMFORT_EXPLANATIONS_I18N.get(lang, COMFORT_EXPLANATIONS_I18N["en"])
    return explanations.get(comfort_level, "")


def get_calculation_method(method: str, language: str | None) -> str:
    """Get localized calculation method name, falling back to English."""
    lang = _normalize_lang(language)
    methods = CALCULATION_METHOD_I18N.get(lang, CALCULATION_METHOD_I18N["en"])
    return methods.get(method, method)
