let arr = [-5, -2, -9]

let is_sorted = true

for(let i = 0 ; i < arr.length - 1 ; i++){
    if (arr[i+1] < arr[i]){
        is_sorted = false

    }

}
console.log(is_sorted)