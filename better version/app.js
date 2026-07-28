// ==========================
// GOOD CHEERS CAFE
// script.js
// ==========================

// Mobile Navigation

const menuBtn = document.querySelector(".menu-btn");
const navLinks = document.querySelector(".nav-links");

menuBtn.addEventListener("click", () => {
    navLinks.classList.toggle("active");
});

// Close menu after clicking a link

document.querySelectorAll(".nav-links a").forEach(link => {
    link.addEventListener("click", () => {
        navLinks.classList.remove("active");
    });
});

// ==========================
// Sticky Navbar Shadow
// ==========================

const header = document.querySelector("header");

window.addEventListener("scroll", () => {

    if (window.scrollY > 50) {

        header.style.boxShadow = "0 10px 25px rgba(0,0,0,.35)";

    } else {

        header.style.boxShadow = "none";

    }

});

// ==========================
// Scroll To Top Button
// ==========================

const topBtn = document.getElementById("topBtn");

window.addEventListener("scroll", () => {

    if (window.scrollY > 400) {

        topBtn.style.display = "flex";

    } else {

        topBtn.style.display = "none";

    }

});

topBtn.addEventListener("click", () => {

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

});

// ==========================
// Reservation Form
// ==========================

const form = document.getElementById("reservationForm");

form.addEventListener("submit", function(e){

    e.preventDefault();

    alert("🎉 Thank you for your reservation!\n\nWe look forward to welcoming you to Good Cheers Cafe.");

    form.reset();

});

// ==========================
// Fade In Animation
// ==========================

const observer = new IntersectionObserver(entries=>{

    entries.forEach(entry=>{

        if(entry.isIntersecting){

            entry.target.classList.add("show");

        }

    });

},{threshold:0.2});

document.querySelectorAll("section").forEach(section=>{

    section.classList.add("hidden");

    observer.observe(section);

});

// ==========================
// Review Slider
// ==========================

const reviews = document.querySelectorAll(".review");

let current = 0;

function showReview(){

    reviews.forEach(review=>{

        review.style.display = "none";

    });

    reviews[current].style.display = "block";

    current++;

    if(current >= reviews.length){

        current = 0;

    }

}

showReview();

setInterval(showReview,4000);

// ==========================
// Button Hover Effect
// ==========================

document.querySelectorAll(".btn").forEach(button=>{

    button.addEventListener("mouseenter",()=>{

        button.style.transform="scale(1.05)";

    });

    button.addEventListener("mouseleave",()=>{

        button.style.transform="scale(1)";

    });

});

// ==========================
// Dynamic Copyright Year
// ==========================

const copyright = document.querySelector(".copyright");

copyright.innerHTML =
`© ${new Date().getFullYear()} Good Cheers Cafe. All Rights Reserved.`;

// ==========================
// Welcome Message
// ==========================

window.addEventListener("load",()=>{

    console.log("Welcome to Good Cheers Cafe!");

});