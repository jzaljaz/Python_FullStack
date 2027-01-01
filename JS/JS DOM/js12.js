var products = [
    {
        id: 1,
        name: "Laptop",
        price: 55000,
        category: "Electronics",
        brand: "Dell",
        stock: 10,
        rating: 4.5,
        available: true
    },
    {
        id: 2,
        name: "Mobile Phone",
        price: 25000,
        category: "Electronics",
        brand: "Samsung",
        stock: 15,
        rating: 4.3,
        available: true
    },
    {
        id: 3,
        name: "Headphones",
        price: 3000,
        category: "Accessories",
        brand: "Sony",
        stock: 20,
        rating: 4.6,
        available: true
    },
    {
        id: 4,
        name: "Keyboard",
        price: 1500,
        category: "Accessories",
        brand: "Logitech",
        stock: 8,
        rating: 4.2,
        available: true
    },
    {
        id: 5,
        name: "Smart Watch",
        price: 5000,
        category: "Wearables",
        brand: "Apple",
        stock: 0,
        rating: 4.7,
        available: false
    },
    {
        id: 6,
        name: "Tablet",
        price: 30000,
        category: "Electronics",
        brand: "Lenovo",
        stock: 12,
        rating: 4.1,
        available: true
    },
    {
        id: 7,
        name: "Mouse",
        price: 1000,
        category: "Accessories",
        brand: "HP",
        stock: 25,
        rating: 4.4,
        available: true
    },
    {
        id: 8,
        name: "Bluetooth Speaker",
        price: 4000,
        category: "Audio",
        brand: "JBL",
        stock: 5,
        rating: 4.5,
        available: true
    }
]


function populatedata(products){
    let htmldata="";

for (let i of products) {
    htmldata +=`
        <div class="col-md-4 mb-4">
            <div class="card shadow">
                <div class="card-body">
                    <h4>${i.name}</h4>

                    <p><strong>Brand:</strong> ${i.brand}</p>
                    <p><strong>Category:</strong> ${i.category}</p>
                    <p><strong>Price:</strong> ${i.price}</p>
                    <p><strong>Rating:</strong> ⭐ ${i.rating}</p>
                    <p><strong>Stock:</strong> ${i.stock}</p>
                    <p><strong>Available:</strong> ${i.available}</p>

                    <button class="btn btn-primary">
                        View Product
                    </button>
                </div>
            </div>
        </div> 
        `;
        }
document.getElementById('i').innerHTML=htmldata;
        }
        populatedata(products)