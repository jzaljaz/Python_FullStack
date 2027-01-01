
let secret = Math.floor(Math.random() * 20) + 1;
let score = 20;
let highestscore = 0;
let gameover = false;

function check() {

    let input = document.getElementById('num').value;

    if (gameover) {
        return;
    }

    if (input === "") {
        document.getElementById('msg').textContent = "No Answer";
    }

    let guess = Number(input);

    if (input === "") {
        return;
    }

    else if (guess == secret) {

        document.getElementById('msg').textContent = "Correct Answer";

        if (score > highestscore) {
            highestscore = score;
        }

        document.getElementById('highscore').textContent = `HIGH SCORE::${highestscore}`;
        document.getElementById('score').textContent = `Score::${score}`;
        document.body.style.backgroundColor = 'green';
        document.getElementById('secret').textContent = secret;

        gameover = true;
    }

    else if (guess > secret) {

        if (score > 1) {
            document.getElementById('msg').textContent = "Too High";
            score--;
            document.getElementById('score').textContent = score;
        }
        else {
            score = 0;
            document.getElementById('msg').textContent = "You Lost Game";
            document.getElementById('score').textContent = score;
            document.getElementById('secret').textContent = secret;
            gameover = true;
        }
    }

    else if (guess < secret) {

        if (score > 1) {
            document.getElementById('msg').textContent = "Too Low";
            score--;
            document.getElementById('score').textContent = score;
        }
        else {
            score = 0;
            document.getElementById('msg').textContent = "You Lost Game";
            document.getElementById('score').textContent = score;
            document.getElementById('secret').textContent = secret;
            gameover = true;
        }
    }
}


function again() {

    secret = Math.floor(Math.random() * 20) + 1;
    score = 20;
    gameover = false;

    document.getElementById('num').value = "";
    document.getElementById('msg').textContent = "Start Guessing";
    document.getElementById('score').textContent = "Score::20";
    document.getElementById('secret').textContent = "(())";

    document.body.style.backgroundColor = 'brown';
}



//textcontent oke use aak instead of innerhtml..also otta linel cheythu