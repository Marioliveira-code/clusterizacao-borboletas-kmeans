import pandas as pd

# Criando os dados das borboletas
data = [
    ["Brephidium exilis","Borboleta-anã-azul","Azul","Cores sólidas",1.5,"Desertos e áreas secas"],
    ["Zizula hylax","Azulzinha-oriental","Azul claro","Simples",2,"Pradarias tropicais"],
    ["Leptotes pirithous","Azulzinho-comum","Azul acinzentado","Manchas finas",2.5,"Áreas abertas"],
    ["Cupido minimus","Azul-anão","Azul prateado","Simples",2.8,"Campos europeus"],
    ["Euchloe ausonia","Aurora-das-paredes","Branco","Manchas verdes",3,"Regiões rochosas"],
    ["Pieris rapae","Branca-da-couve","Branco","Liso",4,"Áreas agrícolas"],
    ["Vanessa cardui","Borboleta-das-damas","Laranja","Manchas pretas",5,"Ambientes variados"],
    ["Danaus chrysippus","Monarca-africana","Laranja","Padrão contrastante",6,"Savanas"],
    ["Heliconius erato","Helicônio-vermelho","Vermelho","Listas pretas",6.5,"Florestas tropicais"],
    ["Morpho helenor","Morpho-azul","Azul metálico","Liso",7,"Florestas tropicais"],
    ["Agraulis vanillae","Julia","Laranja intenso","Manchas pretas",7.5,"Regiões tropicais"],
    ["Junonia evarete","Olho-de-pavão","Laranja","Olhos falsos",8,"Campos e jardins"],
    ["Papilio polyxenes","Cauda-de-andorinha-preta","Preto","Manchas amarelas",8.5,"Pradarias"],
    ["Papilio machaon","Cauda-de-andorinha-amarela","Amarelo","Listas pretas",9,"Regiões temperadas"],
    ["Idea leuconoe","Borboleta-arroz","Branco","Listas pretas",10,"Florestas úmidas"],
    ["Caligo memnon","Borboleta-coruja","Marrom","Olhos grandes",11,"Florestas tropicais"],
    ["Parthenos sylvia","Clipper","Azul e preto","Padrão geométrico",12,"Florestas tropicais"],
    ["Charaxes jasius","Imperador","Marrom escuro","Bordas irregulares",13,"Regiões mediterrâneas"],
    ["Hypolimnas bolina","Grande-eggfly","Preto","Manchas iridescentes",13.5,"Regiões tropicais"],
    ["Papilio troilus","Cauda-de-andorinha-verde","Preto esverdeado","Manchas claras",14,"Florestas"],
    ["Papilio cresphontes","Gigante-cauda-de-andorinha","Amarelo e preto","Padrão contrastante",15,"Américas"],
    ["Morpho menelaus","Morpho-imperial","Azul brilhante","Liso",16,"Florestas tropicais"],
    ["Ornithoptera priamus","Pássaro-do-paraíso","Verde metálico","Padrão vívido",17,"Florestas tropicais"],
    ["Ornithoptera croesus","Pássaro-do-paraíso-dourado","Dourado","Listas pretas",18,"Ilhas tropicais"],
    ["Troides aeacus","Asa-dourada","Amarelo intenso","Contraste preto",18.5,"Florestas asiáticas"],
    ["Papilio antimachus","Cauda-de-andorinha-africana","Laranja claro","Manchas suaves",19,"Florestas africanas"],
    ["Ornithoptera goliath","Pássaro-do-paraíso-golias","Verde e preto","Padrão forte",20,"Florestas tropicais"],
    ["Attacus atlas","Mariposa-atlas","Marrom avermelhado","Desenho complexo",22,"Florestas asiáticas"],
    ["Coscinocera hercules","Mariposa-hércules","Marrom claro","Padrão ondulado",25,"Florestas australianas"],
    ["Thysania agrippina","Mariposa-bruxa-branca","Cinza claro","Padrão marmorizado",28,"Florestas tropicais"],
    ["Argema mittrei","Mariposa-cometa","Madrepérola","Caudas longas",30,"Florestas de Madagascar"]
]

# Criando o DataFrame
columns = [
    "nome_cientifico",
    "nome_popular",
    "cor_dominante",
    "padrao",
    "tamanho_cm",
    "habitat"
]

borboletas = pd.DataFrame(data, columns=columns)

# Salvando em CSV
borboletas.to_csv("borboletas_mundo.csv", index=False, encoding="utf-8")

# Visualização inicial
borboletas.head()
