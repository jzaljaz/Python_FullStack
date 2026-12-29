// //arrow function
// sum=(a,b)=>console.log(a+b)
// product=(a,b,c)=>console.log(a*b*c)
//
// product(1,2,3)
// sum(1,2)

//name value of an object
//a={'name':'jazal',age:22}
// name=(a)=>a['name']
//
// //lenght of string
//         length=(a)=>a.length()
//  //square of a number
//         (n)=>n**2
//    //fisrt element of a list
//         (l)=>l[0]







function vow(s){
    cnt=0
    v="AEIOUaeiou"
    for(let i of s){
        if (v.includes(i)){
            cnt++
        }



    }
    return cnt
}
console.log(vow("aeiou"))



//MAP,REDUCE,FILTER
var p = [
    {'name': 'laptop', 'price': 50000},
    {'name': 'phone', 'price': 20000},
    {'name': 'watch', 'price': 3000},
    {'name': 'Tablet', 'price': 25000}
];
// 1. Print product names in uppercase
p.map((i)=>i.name.toUpperCase())
// 2. Print products with price greater than 10000
p.filter((i)=>i.price>1000)

// 3. Find total price of all products
p.reduce((a,b)=>a+b.price,0)

