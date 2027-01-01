var students=[
    {"name":"Rahul","age":23,"place":"ekm"},
    {"name":"Ramu","age":29,"place":"tsr"},
    {"name":"Sree","age":22,"place":"alpy"}
]


function populatedata(students){
    let htmldata=""
    for(let i of students){
        htmldata +=`
            <tr>
                <td>${i.name}</td>
                <td>${i.age}</td>
                <td>${i.place}</td>
            </tr>
`;
    }
    document.getElementById('table2').innerHTML=htmldata;
}

populatedata(students)