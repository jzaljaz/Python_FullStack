let secret=Math.floor(Math.random()*20)+1
let score=20
let highestscore=0
let gameover=false;

alert(`Secret,${secret}`);

function check(){
    if(gameover){
        return;
    }
    let guess=document.getElementById('num').value;

if(guess==secret){
    var st=document.getElementById('msg');
    st.innerHTML="Correct Answer";
    var high=document.getElementById('highscore');
    high.innerHTML=`High score:${score}`;
    var sc=document.getElementById('score');
    sc.innerHTML=`Score::${score}`;
    document.body.style.backgroundColor='green';
    var s=document.getElementById('secret');
    s.innerHTML=`${secret}`;

}
else if(guess==" "){
    var st=document.getElementById('msg');
    st.innerHTML="No Answer"
}
else if(guess > secret){
    var st=document.getElementById('msg');
    st.innerHTML="Too High"
    score-=1
}
else if(guess < secret){
    var st=document.getElementById('msg');
    st.innerHTML="Too Low"
        score-=1
}
gameover=true;}




//textcontent oke use aak instead of innerhtml..also otta linel cheythu