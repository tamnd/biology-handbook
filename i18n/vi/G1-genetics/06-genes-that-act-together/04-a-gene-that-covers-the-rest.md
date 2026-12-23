---
title: Một gene phủ lên những gene còn lại
source: content/G1-genetics/06-genes-that-act-together/04-a-gene-that-covers-the-rest.md
source_hash: 6d84ee08
translator: agent:g1-c1-06
reviewed_by: ""
---

Quả bí mùa hè có ba màu: trắng, vàng và xanh. Hai gene đặt màu, và lần nữa chúng hoạt động trong một con đường, nhưng lần này gene che làm việc của nó qua allele trội của nó, không phải allele lặn. Gọi gene màu là $Y$: một cây $Y\_$ tạo sắc tố vàng và một cây $yy$ tạo sắc tố xanh. Gọi gene thứ hai là $W$. Một cây có ít nhất một $W$ tạo một chất chặn ngăn bất kì sắc tố nào được đặt vào quả, nên quả trắng bất kể gene $Y$ sẽ tạo ra gì. Chỉ một cây $ww$ mới để màu lọt qua [@griffiths2020].

Hãy đọc điều đó như một con đường, như ở bên trái @fig:g1-06-dominant-epistasis. Gene $W$ nằm trên bước màu. Ở dạng trội của nó, nó tạo một chất chặn, và chất chặn tắt bước màu đi. Vậy một cây $W\_$ không đặt sắc tố nào và quả trắng, dù gene $Y$ là $YY$, $Yy$ hay $yy$. Chỉ khi cây là $ww$, không có chất chặn, bước màu mới chạy; khi đó gene $Y$ đặt sắc độ, vàng cho $Y\_$ và xanh cho $yy$. Vậy kiểu gene trội $W\_$ che gene $Y$. Một allele trội của $W$ là đủ để làm điều đó, và đó là dấu hiệu của trường hợp này.

::: definition def:dominant-epistasis (Át chế trội)
**Át chế trội** là át chế trong đó allele trội của một gene che tác dụng của một gene thứ hai. Một allele trội của gene che là đủ; chỉ kiểu gene đồng hợp lặn mới để gene thứ hai lộ ra. Ở bí mùa hè, $W\_$ át chế gene $Y$: một cây $W\_$ thì trắng bất kể các allele $Y$ của nó. Một phép lai giữa hai thể dị hợp kép cho tỉ lệ mười hai trên ba trên một.
:::

Hãy làm phép lai trong @fig:g1-06-dominant-epistasis. Cả hai cây bố mẹ đều là $WwYy$, những cây trắng mỗi cây mang một $w$ ẩn và một $y$ ẩn. Mười sáu ô sắp thành các nhóm thông thường. Chín cây $W\_Y\_$ và ba cây $W\_yy$ đều mang một $W$, nên cả mười hai cây tạo chất chặn và cả mười hai cây đều trắng. Đó là chín cộng ba, mười hai trắng. Ba cây $wwY\_$ không có chất chặn và tạo màu vàng: ba vàng. Một cây $wwyy$ không có chất chặn và là $yy$, nên nó xanh: một xanh. Bốn nhóm của phép lai hai tính gộp thành ba lớp: mười hai trắng trên ba vàng trên một xanh.

::: figure fig:g1-06-dominant-epistasis {fig=g1-06-dominant-epistasis width=1 alt="Bên trái, một con đường: gene W ở dạng trội tạo một chất chặn tắt bước màu đi; dưới nó là bước màu, chạy khi cây là w w, với gene Y đặt vàng hay xanh. Một ghi chú nói bất kì W nào cũng khiến quả trắng. Bên phải, một hình vuông Punnett bốn nhân bốn cho W w Y y lai với W w Y y, mười sáu ô gắn nhãn kiểu gene của chúng. Chín ô có W và Y và ba ô là W với y y đều được tô trắng và ghi trắng, mười hai ô cả thảy; ba ô là w w với Y được tô vàng và ghi vàng; một ô w w y y được tô xanh và ghi xanh. Dưới cùng, các phép đếm ghi mười hai trắng trên ba vàng trên một xanh."}
Trái: con đường màu của bí. Một $W$ trội tạo một chất chặn tắt bước màu đi; chỉ một cây $ww$ mới chạy bước đó, và gene $Y$ khi đó đặt vàng hay xanh. Phải: phép lai $WwYy \times WwYy$. Cả mười hai cây mang một $W$ đều trắng, nên chín cây $W\_Y\_$ và ba cây $W\_yy$ nhập vào một lớp. Chín trên ba trên ba trên một thành mười hai trên ba trên một.
:::

::: example ex:g1-06-squash-count (Số đếm trông đợi cho mười hai trên ba trên một)
Giả sử một người trồng nuôi $N = 640$ cây từ các phép lai $WwYy \times WwYy$. Lớp trắng lấy $12/16$, lớp vàng $3/16$ và lớp xanh $1/16$. Vậy
$$ 640 \times \tfrac{12}{16} = 480 \quad\text{trắng}, $$
$$ 640 \times \tfrac{3}{16} = 120 \quad\text{vàng}, $$
$$ 640 \times \tfrac{1}{16} = 40 \quad\text{xanh}. $$
Ba số cộng lại là $480 + 120 + 40 = 640$. Lớp trắng lớn vì một allele trội của gene che, có mặt ở mười hai trong mười sáu cây, là đủ để che màu.
:::

Dấu hiệu của át chế trội là một lớp bị che lớn, mười hai phần mười sáu, dựng từ chín cây $W\_Y\_$ nối với ba cây $W\_yy$. Hãy so với át chế lặn của @sec:a-colour-that-hides-a-colour, nơi lớp bị che chỉ là bốn phần mười sáu. Kích cỡ của lớp bị che cho bạn biết bạn có kiểu át chế nào. Một tỉ lệ mười hai trên ba trên một chỉ về một allele trội tắt một con đường đi; một tỉ lệ chín trên ba trên bốn chỉ về một kiểu gene lặn làm điều ấy. Gene che là cùng một ý tưởng trong cả hai; cái khác là cần bao nhiêu allele để che.

::: check chk:g1-06-squash-white
Một cây bí mùa hè là $Wwyy$. Quả nó trắng, vàng hay xanh? Gene nào đang che gene nào, và cần bao nhiêu allele $W$?
:::

::: check chk:g1-06-twelve-three-one-genotypes
Hãy tách tỉ lệ mười hai trên ba trên một trở lại thành các phần mười sáu. Những kiểu gene nào tạo nên lớp trắng mười hai phần mười sáu, và những kiểu gene nào tạo nên lớp xanh một phần mười sáu?
:::

::: check chk:g1-06-dominant-vs-recessive
Cả một tỉ lệ mười hai trên ba trên một lẫn một tỉ lệ chín trên ba trên bốn đều đến từ một gene che. Từ kích cỡ của lớp bị che, làm sao bạn phân biệt tỉ lệ nào có allele che trội và tỉ lệ nào có allele che lặn?
:::
