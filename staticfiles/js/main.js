
let itemUrl = 'http://127.0.0.1:8000/api/Items/'


let getItems = () =>  {

  fetch(itemUrl)
      .then(response => response.json())
      .then(data => {
          search_Items(data)
      })
}

let search_Items = (searchData) => {
    let input = document.getElementById('Search').value
    input = input.toLowerCase();
    let ItemCard = document.querySelector('#item-list')
    ItemCard.innerHTML = ''

    for (i = 0; i < searchData.length; i++) {
        let item = searchData[i]

        if (item.ItemName.toLowerCase().includes(input)) {
            const elem = document.createElement('p')
            elem.innerHTML = `
            <div class ='add-item'>
                ${item.ItemName}, 
                Price: ${item.ItemPrice}
                <a href = ''><input type="submit" value='Add to Cart' class='Subbutton' data-item='${item.Itemid}'/></a>
            </div>
            `
            ItemCard.appendChild(elem)
        }
    }
    addItemCart()
}



function getCookie(name) {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(';').shift();
}

const csrfToken = getCookie('csrftoken');

let addItemCart = () => {
    let sumbitBtns = document.getElementsByClassName('Subbutton')
  
    for (let i = 0; sumbitBtns.length > i; i++) {
      sumbitBtns[i].addEventListener('click', (e) => {
        let Item = e.target.dataset.item
        let quantity = 1
        fetch('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/items/', {
            method: 'POST',
            headers: {
              'Accept': 'application/json',
              'Content-Type': 'application/json;charset=UTF-8',
              'X-CSRFToken': csrfToken,
            },
            body: JSON.stringify({
              'Items_id': Item,
              'quantity': quantity
            })
          })
          .then(response => response.json())
          .then(data => {
            console.log('Success:', data)
          })
      })
    }
  }

getItems()
