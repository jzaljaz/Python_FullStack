//variables

    //var

    //let

    //cont

var x=10
let y=20
const z= 10 //we cannot modify it z=z+10 cannot be done



//DATATYPES

    //int,float
let a=10; //int
let b=11.01; //float

    //string
let s="hello";

    //bool
    let p=true;

    //null
    let k=null;

    //undefined
    let m;


//typeof--to find type



//sequence.length
    let s= 'hello'
    console.log(s[2])


//non primitives-arrays, objects
//Arrays
    let a=[10,20,30]//array

    let b=['red','green']

    let c=[10,'red',20,'green']

    console.log(c[3])

//Objects
//using literal
    //let a={property:value,property:value,...}
    let p={"name":"jazal","age":23,"place":"ekm","getage":function(){console.log("hello")}}
    console.log(p)
    console.log(p['name'],p.name) // 2um same op tharum
    console.log(p['age'],p.age)
    console.log(p['place'],p.place)
    p['getage'] //direct
    p.getage()


//using Class



//Operators
//arithmetic +-/* ** ++ __
//relatonal ==(compare value) ===(compare value and dtype) < > <= >= !=
//assignment   = += -= *= /+ ++= --=
//logical   and(&&) or(||) not(!)
//ternary operator
    //condition? true statement:false statement
    let n=prompt("enter num")
n%2==0?console.log("EVEN"):console.log("ODD")




var n = "Arun";
var a = 23;

console.log("Name is", n, "and age is", a);

console.log(`Name is ${n} and age is ${a}`);



//CONDITIONAL STATEMENTS
// IF ELSE

let num = prompt("Enter your number");

// checks whether number is positive, negative or zero

if (num > 0) {
    console.log("Positive");
}
else if (num < 0) {
    console.log("Negative");
}
else {
    console.log("Zero");
}




//SWTICH CASE


let d = prompt("Enter the number");

switch (d) {
    case '1':
        console.log("Sunday");
        break;

    case '2':
        console.log("Monday");
        break;

    case '3':
        console.log("Tuesday");
        break;

    case '4':
        console.log("Thursday");
        break;

    case '5':
        console.log("Friday");
        break;

    case '6':
        console.log("Saturday");
        break;
}






// while
let i = 1;

while (i <= 10) {
    console.log(i);
    i++;
}


// for
for (let i = 1; i <= 10; i++) {
    console.log(i);
}


// do-while
let j = 1;

do {
    console.log(j);
    j++;
} while (j <= 10);



//for -of seaquence iteration
//eg: string,array
var s = "hello";

for (let i of s) {
    console.log(i);
}



var a = [10, 20, 30];

for (let i of a) {
    console.log(i);
}





//for - in object iteration

var p = {
    name: "Arun",
    age: 23,
    place: "ekm"
};

for (let i in p) {
    console.log(i);   //name,age,place    // property name
    console.log(p[i]);  //arun 23 ekm  // property value
}







// 1. Write a program using do-while loop to print numbers from 1 to 10.

let i = 1;

do {
    console.log(i);
    i++;
} while (i <= 10);


// 2. Write a program to print "fizz" if the number is divisible by 5,
//    "buzz" if it is divisible by 3,
//    "fizzbuzz" if it is divisible by 15,
//    otherwise print the number.

let num = 1;

while (num <= 100) {

    if (num % 15 === 0) {
        console.log("fizzbuzz");
    }
    else if (num % 5 === 0) {
        console.log("fizz");
    }
    else if (num % 3 === 0) {
        console.log("buzz");
    }
    else {
        console.log(num);
    }

    num++;
}


// 3. Write a program to print the series 10, 9, 8, ... 1.

for (let i = 10; i >= 1; i--) {
    console.log(i);
}


// 4. Write a program to print the multiplication table of a number.

let n = prompt("Enter a number");

for (let i = 1; i <= 10; i++) {
    console.log(`${n} x ${i} = ${n * i}`);
}


// 5. Write a program to find the sum of the first 10 even numbers.

let sum = 0;

for (let i = 2; i <= 20; i += 2) {
    sum = sum + i;
}

console.log(sum);


// 6. Write a program to print each character of a string using for-of loop.

let s = "hello";

for (let i of s) {
    console.log(i);
}


// 7. Write a program to print each element of an array using for-of loop.

let a = [10, 20, 30];

for (let i of a) {
    console.log(i);
}


// 8. Write a program to print the keys/properties and values of an object
//    using for-in loop.

let p = {
    name: "Arun",
    age: 23,
    place: "ekm"
};

for (let i in p) {
    console.log(i); //name,age,place
    console.log(p[i]); //Arun,23,ekm
}


//LOOP CONTROL STATEMENTS
 //break-- exit from the loop
 //continue-- to skip an iteration