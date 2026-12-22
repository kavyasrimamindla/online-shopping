document.querySelector('#inc').addEventListener('click',manageqty);
document.querySelector('#dec').addEventListener('click', manageqty);

function manageqty(event){
    let txtbox;
    txtbox=document.querySelector('#qty');
    if(event.target.innerText == '+'){
        txtbox.value=parseInt(txtbox.value)+1;
    }
    if(event.target.innerText == '-'){
        if(parseInt(txtbox.value)>1)
        txtbox.value=parseInt(txtbox.value)-1;
    }
    event.preventDefault();
}