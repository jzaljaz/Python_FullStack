

//FUNCTIONS


// function greet(n){
//     console.log(`hello ${n}`)
// }
// greet("Jazal")



// function add(n,m){
//     s=n+m
//     return s}
//
// s=add(2,3)
// console.log(`SUm is ${s}`)




// 1. Define a function to print the multiplication table of a number entered by user
function mul(x){
    for(i=1;i<=10;i++){
        console.log(x*i)}}
mul(6)


// 2. Define a function to enter a name 5 times, each time print 'hello 'name'
function name(a){
    for(i=0;i<5;i++){
    console.log(`Name: ${a}`)
}}
name('jazal')
// 3. Define a function to print the reverse of a string
function revs(s){
    rev=""
    for(i of s){
        rev=i+rev

    }        return rev}
console.log(revs("jazal"))




// 4. Define a function that allows 3 attempts to enter the correct password,
//    if entered correct password at any attempt print "Login Successful"
//    and stop the loop, if 3 attempts fail, print "Account Locked"

function password(xx){
    for(i=0;i<3;i++){
        if(xx=='abcd'){
            console.log("LOGIN SUCCESS")
        }
        if(i==2){
            console.log("ACCOUNT LOCKED")
        }
    }
}
password("asc")