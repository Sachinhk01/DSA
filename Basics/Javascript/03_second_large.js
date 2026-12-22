let num = [10, 20, 30, 40, 50]

let sum = num[0]



let high = 0 

for(let i = 0  ; i < num.length ; i++){
    if (sum < num[i]){
        sum = num[i]
    }
}

for(let j = 0 ; j < num.length ; j++){
    if (sum > num[j] && high < num[j]){
        high = num[j]
    }
}


console.log(high)