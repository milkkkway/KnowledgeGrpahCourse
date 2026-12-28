PREFIX = '''
PREFIX : <http://witcher3.ontology/kg#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
'''

QUERIES = {
    '01_toxicity': (
        'Какие навыки и мутации, связанные с токсичностью, совместимы по цвету?',
        '''
SELECT ?mutationName ?skillName
WHERE {
    ?mutation a :Mutation ;
              :referencesStat :Stat_Toxicity ;
              :acceptsSkillColor ?color ;
              rdfs:label ?mutationName .

    ?skill a :Skill ;
           :referencesStat :Stat_Toxicity ;
           :hasColor ?color ;
           rdfs:label ?skillName .
}
'''
    ),
    '02_armor': (
        'Какие техники школ соединены с навыком «Атака — лучшая защита» и для какой брони они предназначены?',
        '''
SELECT ?techniqueName ?armorName
WHERE {
    :Skill_AttackistheBestDefense
        (:connectedToSkill|^:connectedToSkill) ?technique .

    ?technique :appliesToArmorClass ?armor ;
               rdfs:label ?techniqueName .

    ?armor rdfs:label ?armorName .
}
'''
    ),
    '03_next_mutations': (
        'Для каких мутаций «Пронзающий холод» является непосредственной предпосылкой и сколько они стоят?',
        '''
SELECT ?name ?points ?red ?green ?blue
WHERE {
    ?mutation :requiresMutation :Mutation_PiercingCold ;
              rdfs:label ?name ;
              :researchSkillPointCost ?points ;
              :researchRedMutagenCost ?red ;
              :researchGreenMutagenCost ?green ;
              :researchBlueMutagenCost ?blue .
}
'''
    ),
    '04_mutation_total': (
        'Сколько ресурсов нужно для исследования всей цепочки «Проводников магии»?',
        '''
SELECT (SUM(?points) AS ?totalPoints)
       (SUM(?red) AS ?totalRed)
       (SUM(?green) AS ?totalGreen)
       (SUM(?blue) AS ?totalBlue)
WHERE {
    :Mutation_ConductorsofMagic :requiresMutation* ?mutation .

    ?mutation :researchSkillPointCost ?points ;
              :researchRedMutagenCost ?red ;
              :researchGreenMutagenCost ?green ;
              :researchBlueMutagenCost ?blue .
}
'''
    ),
    '05_euphoria_mutagens': (
        'Какие виды больших мутагенов нужны для исследования «Эйфории»?',
        '''
SELECT ?mutagenName
WHERE {
    :Mutation_Euphoria :requiresMutagenColor ?color .

    ?mutagen a :Mutagen ;
             :hasColor ?color ;
             :hasMutagenSize :MutagenSize_Greater ;
             rdfs:label ?mutagenName .
}
'''
    ),
    '06_signs': (
        'Какие мутации допускают навыки ветки «Знаки» в дополнительных слотах по цвету?',
        '''
SELECT ?mutationName
WHERE {
    :SkillTree_Signs :hasColor ?color .

    ?mutation a :Mutation ;
              :acceptsSkillColor ?color ;
              rdfs:label ?mutationName .
}
'''
    ),}