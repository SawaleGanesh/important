
//const arr= [50,'a','b',12, 30]
//const NumArr = arr.filter((curr) => typeof curr=== typeof 1);
//console.log(NumArr);

//function f1(arr){
  // const arr= [50,'a','b',12, 30]
    //const num = [];
    //const str =[]
    //for(let i=0; i<arr.length ; i++){
       // if(typeof arr[1]===typeof 1){
         //   num .push(arr[i]);
           // }
            //num.push(arr[i]);
           //}
            //else{
           //console(num,str);
            //}
    //}

    // rest parameter

    function para(...arr){
        console.log(arr);
    }
        //para(1,2,3,4,5,)

  console.log([] + [] );

  console.log({} + {});

  console.log(null == undefined);
console.log(null === undefined);
// arr d structure

const [first ,lastname]= ["vaishnvi","ganesh"]
console.log(first,lastname );

 // rest parameter
 function sum(...rest){
  return a+b
  const ans =sum(1,2);
  console.log(ans);
 }

 // infinite currying

 function sum (a,b){
  return a+b
 }
 function sum (a){
  return function(b){
    return a+b
  }
 }
 
 var x = 0;
 var y = "o";
 var z =false;
 console.log(x==y) //false;
 console.log(x==z) //true;