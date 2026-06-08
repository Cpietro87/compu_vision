void setup() {
  
  pinMode(13, OUTPUT);
}


void loop() {
  digitalWrite(13, HIGH); // Led Rojo
  delay(1000);                     
  digitalWrite(13, LOW);   
  delay(1000); 

  digitalWrite(9, HIGH); // Led Amarillo 
  delay(1000);                     
  digitalWrite(9, LOW);   
  delay(1000); 

   digitalWrite(7, HIGH); // Led Verde
  delay(1000);                     
  digitalWrite(7, LOW);   
  delay(1000);                    
}