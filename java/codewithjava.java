
import java.util.Scanner;

public class codewithjava { 
  //public static void sonal() {
   //ublic static void printName(String name) {
   // System.out.println(name);

 // }
   
  //public static void printSum(int a, int b){
   // int sum = a + b;
   // System.out.println(sum);
  }
     public static void main (String[]args){
    
 
    // non-primitive type
    // String name = "string";\\
    // string
    // concatenate function
    // string name1 = "aman";
    // string name2 = "aku";
    // string name3 = name1 + " and "+ name2;

    // charAT
    // string name ="aman";

    // System.out.println(name.charAT(1));

    // REPLACE

    // string name = "aman";
    // String name2 = name.replace(old)

    // substring
    // string name = "aman and akku";
    // System.out.println(name.substring(0, 4) );

    // array

    // int age = 30;
    // int physics = 97;
    // int chem = 98;
    // int eng = 99;

    // int[] marks = new int [3];

    // System.out.println(marks[2]);

    // SORT
    // Arrays.sort(mark);
    // int[] marks = {97, 98, 99,};

    // int[][] finalmarks = {{97, 98, 99}, {97, 98, 99}};
    // System.out.println(finalmarks[1][1]);

    // casting example
    // double price = 100.00;
    // double finalprice = price +18;

    // System.out.println(finalprice);
    // int p = 100;
    // int fp = p + (int)18.18;
    // System.out.println(fp);
    // OUPPUT
    // 118.0

    // EXPLICIT CASTING

    // constants
    // int age =30;
    // age = 31;
    // age = 32;

    // final float PI = 3.14F;
    // operators

    // int a = 1;
    // int b = 2;
    // int div = a/b;
    // System.out.println(div);
    // math
    // 5, 6
    // System.out.println(Math.min(5, 6));
    // random
    // System.out.println((int) (Math.random() * 100));

    // how to take input

    // Scanner sc = new Scanner(System.in);
    // System.out.println("input your age: ");
    // int age = sc.nextInt();
    // System.out.println(age);

    // Scanner SC = new Scanner(System.in)
    // System.out.println("input your name : ");
    // String name = sc.next();
    // System.out.println(name);

    // condition
    // boolean isSunUp = false;
    // if (isSunUp == true)
    // System.out.println("day");

    // else

    // System.out.println("night");

    //int age = 19;
    //if (age > 20)
     // System.out.println("can vote");

    //else
     // System.out.println("can not vote");

  //}

//}

// java  break and contunie
  
 // int i = 0;
  //while (true) {
   // if(i == 3){
     // i = i +1;
      //continue;
    //}
    //System.out.println(i);
    //i = i + 1;
    //if(i > 5){
      //break;
    //}
      
  //}


  // TRY - CATCH IN EXCEPTION HANDLING

  // int [] marks = {97, 98, 95};
   //try{
   //System.out.println(marks[5]);
   //} catch(Exception excention){
    //DO SOMETHIN AFTER CATCHING

   //}
   //System.out.println("THE NAME IS  SONAL");
  
   // CLASS METHOD 

 //  System.out.println("HELLO JAVA");
  // System.out.println("HALLO JAVA");

    
  // printName("GANYAA");
  // printSum(2, 9);
  
// mini project 

Scanner sc = new Scanner(System.in);
int myNumber = (int)(Math.random()*100);

do { 
  System.out.println("guess my number(1-100) :");  
  int userNumber = sc.nextInt();

  if(userNumber== myNumber){
    System.out.println("WOOHOO .. CORRECT NUMBER");
  }
 else if(userNumber > myNumber){
  System.out.println("your number is too large");
 }
 else{
  System.err.println("your number is too small");
 }
 System.out.println("my number was :");
  System.out.println(myNumber);
}   
}


