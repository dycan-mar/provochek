
const tweets = [
    {
        author: "Lin ‧₊˚✧",
        handle: "@dinorinaurus",
        body: "GILAAA UDAH GILA BUBAR AJA INDONESIA #INDONESIABUBAR",
        avatar: "🙂",
        time: "3h"
    },
    {
        author: "ERRRRRRR",
        handle: "@ERRRR07",
        body: "bakar mah gedung dpr aja jangan fasilitas pendidikan",
        avatar: "🙂",
        time: "3h"
    },
    {
        author: "min",
        handle: "@tomapplegu",
        body: "bersama pak prawowo no more #indonesiabubar 🥺🥺",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "#1 party anthem",
        handle: "@animethereal",
        body: "EMANG. VIBES BAKAR GEDUNG DPR ANJGGGG",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "ell",
        handle: "@pastrywhips",
        body: "WOI BERANI BIKIN ANGST, KITA BAKAR DPR!!!",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "Jeomju Indonesia 🇮🇩 Park Seo Jun Fans",
        handle: "@Jeomjunesia_id",
        body: "Halo, ini dari Jeomjunesia 💙\n Di tengah situasi Indonesia yang berat belakangan ini, kami ingin menyampaikan rasa peduli dan turut merasakan apa yang sedang dialami bersama. Jeomjunesia selalu berterima kasih atas dukungan dan semangat Jeomju selama ini. Mungkin tidak akan banyak update tentang Seo Jun untuk sementara waktu, ini adalah wujud kecil solidaritas kami atas keadaan yang dialami bersama.\n Langkah kecil ini kami ambil sebagai bentuk doa dan harapan agar keadaan segera membaik. Mari saling menjaga, saling menguatkan, dan tetap berharap pada hari yang lebih tenang di depan.\nWith Love,\n\nJeomjunesia\n#PrayForIndonesia#StaySafe",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "☆cécille☆ 1312",
        handle: "@hayama_akira",
        body: "POLISI PEMBUNUH, INDONESIA BUBAR, ANJING BANGSATTTTTT KONTOLLLLLLLLL, INI NEGARA BUBARRRRRRRRRRRRR🖕hidup mengenaskan amat cok di Indo, yuk kita pindah malay/thai😚🤙#indonesiabubar",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "Rider Api 98 🇮🇩",
        handle: "@riderapi98",
        body: "Demo itu hak kita, tapi tetap damai! Suara lantang lebih kuat kalau tertib dan santun.",
        avatar: "📰",
        time: "5h"
    },
    {
        author: "NusaTmr",
        handle: "@Nusatmr",
        body: "Dukung Demo Damai dan tolak segala macam bentuk anarkisme #Jambi #JambiPride #Damai #MahasiswaJambi",
        avatar: "😊",
        time: "5h"
    },
    {
        author: "Titik putih kehidupan",
        handle: "@cchobi79",
        body: "Beneran lho. Demo di banjarmasin damai karena ketua dprd langsung menemui massa.",
        avatar: "😊",
        time: "5h"
    },

];
async function predict(text,t) {
    const response = await fetch("http://localhost:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    const result = await response.json();
    if (result.hasil > 0) {
        const div = document.createElement("div");
        div.className = "tweet";
        div.innerHTML = `
        <div class="avatar">${t.avatar}</div>
        <div class="content">
          <div><span class="author">${t.author}</span> <span class="handle">${t.handle}</span> · <span class="time">${t.time}</span></div>
          <div class="body">${t.body}</div>
        </div>
      `;
        timeline.appendChild(div);
    }
    console.log(result)
}


const timeline = document.getElementById("timeline");

tweets.forEach(t => {
    predict(t.body,t)
    // const div = document.createElement("div");
    // div.className = "tweet";
    // div.innerHTML = `
    //     <div class="avatar">${t.avatar}</div>
    //     <div class="content">
    //       <div><span class="author">${t.author}</span> <span class="handle">${t.handle}</span> · <span class="time">${t.time}</span></div>
    //       <div class="body">${t.body}</div>
    //     </div>
    //   `;
    // timeline.appendChild(div);
});