const lab = db.getSiblingDB('loja_teste');
lab.clientes.insertMany([{nome:'Ana Souza',cidade:'Porto Alegre',email:'ana@exemplo.test'},{nome:'Bruno Silva',cidade:'Santa Maria',email:'bruno@exemplo.test'},{nome:'Carla Oliveira',cidade:'Júlio de Castilhos',email:'carla@exemplo.test'}]);
lab.produtos.insertMany([{nome:'Teclado Mecânico',preco:249.90,estoque:30},{nome:'Mouse Gamer',preco:119.50,estoque:50},{nome:'SSD 1TB',preco:399,estoque:20}]);
lab.pedidos.insertMany([{cliente:'Ana Souza',status:'pago',valor:249.90},{cliente:'Bruno Silva',status:'pendente',valor:399}]);
