
inicio
ler a distancia da entrega
ler se esta_chovendo( true or false)
definir a taxa base:
	se distancia for menor ou igual a 5km:
	  taxa_base recebe $5,00
	senao, se distancia for maior que 5km e menor ou igual a 10km:
	  taxa_base recebe $8,00
	senao(caso a distancia seja maior que 10km) 
	  taxa_base recebe $10,00
verificar adicional de chuva:
	se esta_chovendo for verdadeiro:
	  valo_final + taxa_base + $2,00 
	senao:
	  valor_final = taxa_base
exibir o valor_final
fim

