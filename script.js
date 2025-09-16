function increment(txt_id){
    myid="qty_"+txt_id;
    // we get reference of textbox
    myid=document.getElementById(myid);
    x=parseInt(myid.value);
    if (x<5){
        myid.value = parseInt(myid.value)+1
    }
}


function decrement(txt_id){
    myid="qty_"+txt_id;
    // we get reference of textbox
    myid=document.getElementById(myid);
    x=parseInt(myid.value);
    if (x>1){
        myid.value = parseInt(myid.value)-1
    }
}
