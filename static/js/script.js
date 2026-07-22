// ==========================================
// SMARTCART AI X
// CURSOR GLOW
// ==========================================

const glow = document.querySelector(".cursor-glow");

document.addEventListener("mousemove", (e) => {

    glow.style.left = e.clientX + "px";
    glow.style.top = e.clientY + "px";

});
// ==========================================
// NAVBAR SCROLL EFFECT
// ==========================================

const navbar = document.querySelector(".navbar");

window.addEventListener("scroll", () => {

    if(window.scrollY > 50){

        navbar.classList.add("scrolled");

    }else{

        navbar.classList.remove("scrolled");

    }

});
// ==========================================
// BUTTON HOVER EFFECT
// ==========================================

document.querySelectorAll(".btn").forEach(button=>{

button.addEventListener("mouseenter",()=>{

button.style.transform="translateY(-6px) scale(1.06)";

});

button.addEventListener("mouseleave",()=>{

button.style.transform="translateY(0) scale(1)";

});

});
// ==========================================
// SHOW / HIDE PASSWORD
// ==========================================

function togglePassword(inputId, icon){

    const input = document.getElementById(inputId);

    if(input.type === "password"){

        input.type = "text";

        icon.classList.remove("ri-eye-line");
        icon.classList.add("ri-eye-off-line");

    }else{

        input.type = "password";

        icon.classList.remove("ri-eye-off-line");
        icon.classList.add("ri-eye-line");

    }

}
// ==========================================
// FORM BUTTON LOADING EFFECT
// ==========================================

document.querySelectorAll("form").forEach(form => {

    form.addEventListener("submit", function () {

        const button = form.querySelector("button");

        if(button){

            button.innerHTML = `
                <i class="ri-loader-4-line"></i> Please Wait...
            `;

            button.disabled = true;

        }

    });

});
// ==========================================
// PRODUCT CARD HOVER EFFECT
// ==========================================

document.querySelectorAll(".product-card").forEach(card=>{

    card.addEventListener("mousemove",(e)=>{

        const rect=card.getBoundingClientRect();

        const x=e.clientX-rect.left;

        const y=e.clientY-rect.top;

        card.style.setProperty("--x",x+"px");
        card.style.setProperty("--y",y+"px");

    });

});
// ==========================================
// WISHLIST
// ==========================================

function toggleWishlist(btn){

    if(btn.innerHTML=="❤"){

        btn.innerHTML="❤️";

    }else{

        btn.innerHTML="❤";

    }

}

// ==========================================
// PRODUCT MODAL
// ==========================================

function showProduct(name,price,image){

document.getElementById("productModal").style.display="flex";

document.getElementById("modalName").innerHTML=name;

document.getElementById("modalPrice").innerHTML="Rs. "+price;

document.getElementById("modalImage").src=image;

}

function closeModal(){

document.getElementById("productModal").style.display="none";

}
// ==========================================
// QUANTITY ANIMATION
// ==========================================

document.querySelectorAll(".qty-btn").forEach(btn=>{

btn.addEventListener("click",()=>{

btn.style.transform="scale(.9)";

setTimeout(()=>{

btn.style.transform="scale(1)";

},120);

});

});
// ==========================================
// REMOVE BUTTON CLICK EFFECT
// ==========================================

document.querySelectorAll(".remove-btn").forEach(btn=>{

btn.addEventListener("click",()=>{

btn.innerHTML="Removing...";

});

});
// ==========================================
// CHECKOUT BUTTON EFFECT
// ==========================================

const checkoutBtn = document.querySelector(".cart-summary .btn");

if(checkoutBtn){

checkoutBtn.addEventListener("mouseenter",()=>{

checkoutBtn.style.boxShadow="0 0 30px rgba(0,245,255,.6)";

});

checkoutBtn.addEventListener("mouseleave",()=>{

checkoutBtn.style.boxShadow="";

});

}
// ==========================================
// AI LOADING EFFECT
// ==========================================

const aiForm=document.querySelector(".ai-form");

if(aiForm){

aiForm.addEventListener("submit",()=>{

const chat=document.querySelector(".chat-area");

const loading=document.createElement("div");

loading.className="typing";

loading.innerHTML=`

<span></span>

<span></span>

<span></span>

`;

chat.appendChild(loading);

const button=document.getElementById("aiButton");

button.innerHTML="Thinking...";

button.disabled=true;

});

}