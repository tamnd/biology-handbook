---
title: Mặt sóng chạy nhanh chừng nào
source: content/F5-mathematical-models-in-biology/13-space/04-how-fast-the-front-runs.md
source_hash: "2f32c213"
translator: agent:f5-ch13
reviewed_by: ""
---

Mặt sóng đang tiến về phía bạn. Muốn tìm tốc độ của nó, đừng nhìn vùng đất đã đầy ở phía sau. Hãy nhìn phần rìa mỏng, nơi vài con đầu tiên sống.

Ở đó $N$ nhỏ so với $K$. Vậy ngoặc $1 - N/K$ gần bằng 1, sự chen chúc chưa có vai trò gì, và phương trình trở nên dễ hơn:

$$ \frac{\partial N}{\partial t} = D \, \frac{\partial^2 N}{\partial x^2} + rN. $$ {#eq:f5-13-edge}

::: definition def:f5-13-travelling-wave (Sóng chạy) {lean="none: a name in words for a kind of movement; no formal statement is made"}
Một **sóng chạy** là một hình dạng di chuyển với tốc độ đều và giữ nguyên hình dạng của nó.
:::

Làn sóng người chạy quanh sân vận động là một ví dụ, và mặt sóng của chuột xạ hương có thể là một ví dụ khác. Trong sân vận động, mỗi người đứng lên rồi lại ngồi xuống, và chỉ có làn sóng đi tiếp.

## Một phỏng đoán với một con số tự do

Rìa hạ xuống theo cách nào? Hãy thử một hàm mũ. Cho mật độ giảm cùng một số lần trong mỗi kilômét, và cho cả hình ấy đi sang phải với tốc độ $v$:

$$ N = N_0 \, \mathrm{e}^{-a(x - vt)}. $$

Số $a$ cho biết rìa dốc chừng nào. Với $a = 0.2$ mỗi kilômét, mật độ giảm còn $\mathrm{e}^{-1}$, khoảng một phần ba, sau 5 kilômét. Tốc độ $v$ là thứ ta cần tìm.

::: derivation der:f5-13-speed (Tốc độ của một rìa có độ dốc a) {lean="none: a short piece of algebra on a trial solution; each step is checked on the page"}
Hãy đặt phỏng đoán vào @eq:f5-13-edge.

*Vế trái.* Thời gian $t$ nằm trong số mũ dưới dạng $+avt$. Vì thế đạo hàm theo $t$ kéo thừa số $av$ xuống:
$$ \frac{\partial N}{\partial t} = a v \, N. $$

*Độ dốc và độ dốc của độ dốc.* Vị trí $x$ nằm ở đó dưới dạng $-ax$. Mỗi đạo hàm theo $x$ kéo xuống một thừa số $-a$, và hai lần thì được $(-a)(-a) = a^2$:
$$ \frac{\partial^2 N}{\partial x^2} = a^2 N. $$

*Gộp lại.* Phương trình trở thành $avN = Da^2 N + rN$. Ở nơi có con vật, $N$ khác không, nên ta được phép chia cho nó, rồi chia cho $a$:
$$ v = D a + \frac{r}{a}. $$ {#eq:f5-13-v-of-a}
:::

Vậy không có *một* tốc độ duy nhất. Mỗi độ dốc có tốc độ riêng. Phần thứ nhất, $Da$, là sức đẩy của di chuyển, lớn khi rìa dốc. Phần thứ hai, $r/a$, là sức đẩy của tăng trưởng, lớn khi rìa thoải, vì rìa ấy đã có sẵn vài con ở xa phía trước.

Hãy điền bảng cho $r = 1.1$ mỗi năm và $D = 27.5$ kilômét vuông mỗi năm.

| Độ dốc $a$, 1/km | 0,05 | 0,1 | 0,2 | 0,4 | 0,8 |
| --- | --- | --- | --- | --- | --- |
| Di chuyển $Da$, km/năm | 1,4 | 2,8 | 5,5 | 11,0 | 22,0 |
| Tăng trưởng $r/a$, km/năm | 22,0 | 11,0 | 5,5 | 2,8 | 1,4 |
| Tốc độ $v$, km/năm | 23,4 | 13,8 | 11,0 | 13,8 | 23,4 |

Hãy vẽ hàng cuối thành một đường cong, và bạn thấy một thung lũng. Đáy của nó nằm ở 11 kilômét mỗi năm, nơi hai sức đẩy bằng nhau.

## Đáy của thung lũng

Hai sức đẩy bằng nhau ở đâu? Đặt $Da = r/a$. Khi đó $a^2 = r/D$, nên $a = \sqrt{r/D}$. Đặt giá trị này vào @eq:f5-13-v-of-a. Cả hai phần đều cho $\sqrt{rD}$, và cộng lại

$$ v = 2\sqrt{rD}. $$ {#eq:f5-13-front-speed}

Đó có phải điểm thấp nhất trong mọi trường hợp không? Hãy so bất kì $a$ nào khác với nó. Hiệu số là một bình phương:

$$ D a + \frac{r}{a} - 2\sqrt{rD} = \left( \sqrt{Da} - \sqrt{\frac{r}{a}} \right)^2. $$

Hãy khai triển ngoặc để kiểm tra: phần giữa là $2\sqrt{Da} \sqrt{r/a} = 2\sqrt{rD}$. Một bình phương không bao giờ nhỏ hơn không, nên không $a$ nào cho tốc độ thấp hơn.

Trong tất cả các tốc độ ấy, mặt sóng chọn tốc độ nào? Nếu lúc đầu đã có một cái đuôi dài và mỏng các con vật trên khắp vùng đất, nó sẽ chạy nhanh hơn, vì nơi nào cũng đã có sẵn những con đầu tiên. Nhưng chuột xạ hương bắt đầu ở một nơi, và ở xa thì không có con nào. Với một khởi đầu như thế, câu trả lời là đáy của thung lũng.

::: principle prin:f5-13-lowest-speed (Mặt sóng chọn tốc độ thấp nhất) {scope="logistic growth, small steps by chance, the same land everywhere" evidence=ev:f5-13-ciliate-front lean="none: a theorem on partial differential equations that is outside the Lean library of the volume"}
Cho mật độ tuân theo @eq:f5-13-fisher, và cho lúc đầu không có con vật nào ở xa hơn một nơi nào đó. Khi ấy, sau một thời gian dài, mặt sóng đi với tốc độ $2\sqrt{rD}$, do tốc độ tăng trưởng và hệ số khuếch tán cùng nhau quy định.
:::

Kolmogorov, Petrovsky và Piskunov đã chứng minh điều này [@kolmogorov1937]. Ta mượn kết quả ấy, và kiểm tra nó bằng máy tính ở dưới.

Công thức nói gì? Giới hạn $K$ không có trong đó. Mặt sóng không bận tâm vùng đất phía sau đầy chừng nào. Vì vậy bấy nhiêu chuột xạ hương thêm vào của năm 1927 không làm rìa đi nhanh hơn: *chúng ở sai chỗ*, xa phía sau mặt sóng. Rìa được kéo đi bởi vài con ở phía trước.

::: example ex:f5-13-speed-with-units (Mặt sóng của chuột xạ hương)
Với $r = \qty{1.1}{1/yr}$ và $D = \qty{27.5}{km^2/yr}$, tốc độ là
$$ v = 2\sqrt{\qty{1.1}{1/yr} \times \qty{27.5}{km^2/yr}} = \qty{11}{km/yr}. $$
Đơn vị khớp: căn của kilômét vuông chia cho bình phương năm là kilômét mỗi năm, một tốc độ.

Bây giờ cho tăng trưởng gấp bốn, vẫn đi lang thang như cũ:
$$ v = 2\sqrt{\qty{4.4}{1/yr} \times \qty{27.5}{km^2/yr}} = \qty{22}{km/yr}. $$
Tốc độ gấp hai, chứ không gấp bốn.
:::

Công thức còn có một bề rộng. Độ dốc ở đáy là $\sqrt{r/D}$, nên rìa mờ dần trên một đoạn dài khoảng $\sqrt{D/r}$. Với các con số của ví dụ, đó là 5 kilômét. Một mặt sóng mỏng như thế trông như một đường kẻ trên bản đồ, và chỉ nhờ vậy mới có người vẽ được đường bao.

## "Một thời gian dài" là bao lâu?

Trong lần chạy của @fig:f5-13-front, nơi có nửa mật độ đi được 9,2 kilômét ở năm thứ 6, 10,1 ở năm thứ 10 và 10,7 ở năm thứ 25. Vậy tốc độ tiến đến 11 một cách chậm rãi, và từ phía dưới.

::: simulation sim:f5-13-front (Một vùng sống lan dọc bờ biển) {sim=front}
Chương trình `front` cho các con vật đi lang thang dọc một bờ biển và sinh con. Mật độ tuân theo khuếch tán và tăng trưởng logistic. Các con số là tự đặt ra: $r = 1$ mỗi năm và $D = 25$ km² mỗi năm. Lúc đầu, 5 km đầu tiên đã đầy, và xa hơn thì chưa có con nào. Mặt sóng là nơi mật độ bằng nửa giới hạn, và chương trình ghi đường đi ấy vào `sims/F5/front/out/`. Lý thuyết cho tốc độ $2\sqrt{rD}$, ở đây là 10 km mỗi năm. Năm thứ 10, mặt sóng đi 9,04 km mỗi năm, và năm thứ 50 là 9,85. Khi ấy nó ở km 464. Như vậy tốc độ tiến chậm đến giá trị của lý thuyết, từ phía dưới.

*Điều nó bỏ qua.* Bờ biển là một đường thẳng, chỗ nào cũng như nhau. Con vật đi từng bước nhỏ, còn vài con đi xa có thể làm vùng sống lan nhanh hơn. Ở xa phía trước mặt sóng, chương trình đếm cả những phần rất nhỏ của một con vật, còn những con vật nguyên vẹn thì cho mặt sóng chậm hơn.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/front -d 100`. Với khuếch tán gấp bốn, tốc độ lúc cuối là 19,71 km mỗi năm, gấp đôi. Sau đó hãy chạy với `-r 4 -years 12.5`. Trước hết hãy nói tăng trưởng gấp bốn làm tốc độ thay đổi ra sao.
:::

::: check chk:f5-13-limits-of-speed
$2\sqrt{rD}$ cho gì khi không ai di chuyển, và khi không ai sinh con? Điều đó có khớp với những gì bạn biết về hai trường hợp ấy không?
:::

::: check chk:f5-13-gene-speed
Một allele mới có lợi thế $s = 0.01$ trong mỗi thế hệ, và $D = 1250$ kilômét vuông mỗi thế hệ. Đây là các con số tự đặt ra. Nó đi nhanh chừng nào, và cần bao nhiêu thế hệ để đi 1 000 kilômét?
:::
