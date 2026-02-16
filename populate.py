from app import app, db
from app.models import Carro
import random

marcas_modelos = {
    "Toyota": ["Hilux SRX", "Corolla Altis", "Yaris XLS", "SW4 Diamond"],
    "Honda": ["Civic Touring", "HR-V EXL", "City Touring", "CR-V"],
    "Chevrolet": ["S10 High Country", "Onix Premier", "Tracker", "Cruze"],
    "Fiat": ["Toro Volcano", "Strada Ranch", "Pulse Audace", "Fastback"],
    "Volkswagen": ["Amarok V6", "Nivus Highline", "T-Cross", "Jetta GLI"],
    "Ford": ["Ranger Limited", "Bronco Sport", "Maverick", "Mustang GT"],
    "BMW": ["320i M Sport", "X1", "X3", "X5"],
    "Mercedes-Benz": ["C180", "GLA 200", "GLE 400", "A200"]
}

combustiveis = ["Gasolina", "Diesel", "Flex", "Híbrido"]
imagens = ["hilux.jpg", "civic.jpg", "s10.jpg"] 
destaques = ["LAUDO APROVADO", "ÚNICO DONO", "REVISADO", "GARANTIA", None, None, None]

with app.app_context():
    # Verifica se já existem muitos carros para não duplicar
    if Carro.query.count() < 10:
        print("Gerando 100 carros de exemplo para encher o estoque...")
        carros_para_adicionar = []
        
        for i in range(100):
            marca = random.choice(list(marcas_modelos.keys()))
            modelo = random.choice(marcas_modelos[marca])
            ano = random.randint(2018, 2025)
            km = random.randint(0, 120000)
            
            # Preço aleatório realista (entre 80k e 400k)
            base_price = random.randint(80, 400) * 1000
            preco = float(base_price)
            
            # 20% de chance de ter promoção
            preco_promocional = None
            if random.random() < 0.2:
                preco_promocional = preco * 0.9 # 10% de desconto
            
            novo_carro = Carro(
                marca=marca,
                modelo=modelo,
                ano=ano,
                preco=preco,
                preco_promocional=preco_promocional,
                km=km,
                combustivel=random.choice(combustiveis),
                imagem=random.choice(imagens),
                destaque_tag=random.choice(destaques)
            )
            carros_para_adicionar.append(novo_carro)
            
        db.session.add_all(carros_para_adicionar)
        db.session.commit()
        print("✅ 100 Carros adicionados com sucesso!")
    else:
        print("ℹ️ O banco já possui carros cadastrados.")
