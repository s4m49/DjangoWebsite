
let itemUrl = 'http://127.0.0.1:8000/api/Items/'


let getItems = () =>  {

  fetch(itemUrl)
      .then(response => response.json())
      .then(data => {
          search_Items(data)
      })
}
// Gets the list of items.


let search_Items = (searchData) => {
    let input = document.getElementById('Search').value
    input = input.toLowerCase();

    let ItemCard = document.querySelector('#item-list')
    ItemCard.innerHTML = ''
    // appending to the item-list in with the html id.
    for (i = 0; i < searchData.length; i++) {
        let item = searchData[i]

        if (item.ItemName.toLowerCase().includes(input)) {
          // looping through the items that match the search.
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





let addItemCart = () => {
    let sumbitBtns = document.getElementsByClassName('Subbutton')

    for (let i = 0; sumbitBtns.length > i; i++) {
      sumbitBtns[i].addEventListener('click', (e) => {
        // we are waiting for the button to be clicked.
        let Item = e.target.dataset.item
        let quantity = 1
        console.log('Success' , Item)
        fetch('http://127.0.0.1:8000/api/carts/6ff2debf-dcc6-4f34-bcf3-3f124949e165/items/', {
            method: 'POST',
            headers: {
              'Accept': 'application/json',
              'Content-Type': 'application/json;charset=UTF-8',
            },
            body: JSON.stringify({
              'Items_id': Item,
              'quantity': quantity
            })
          })
          // This is the data being posted to the api.
          .then(response => response.json())
          
      })
    }
  }

getItems()
