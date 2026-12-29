---
title: Gấp mấy lần trọng lực?
source: content/F7-laboratory-methods/05-spinning/02-how-many-times-gravity.md
source_hash: "4d470bda"
translator: agent:f7-ch05
reviewed_by: ""
---

Hãy quay tay cầm của một cái rổ vẩy rau. Các giọt nước rời lá và đập vào thành. Giả sử cái rổ có bán kính \qty{10}{cm} và quay mười vòng trong một giây. Đến cuối mục này bạn sẽ biết rằng những lá ở mép rổ bị ép vào thành mạnh gấp bốn mươi lần khi chúng nằm trên đĩa.

## Vì sao hạt đi ra phía ngoài

Một vật đang chuyển động thì cứ đi thẳng, trừ khi có một lực thay đổi điều đó. Muốn ở lại trên một vòng tròn, chiếc lá phải luôn bị đẩy về phía trục, và thành rổ làm việc ấy.

Bây giờ hãy nhìn từ trên xuống một hạt trong một cái ống đang quay, như trong @fig:f7-05-tube-turning. Phần nước bên cạnh hạt được giữ trên vòng tròn của nó nhờ áp suất của phần nước ở xa trục hơn. Cũng áp suất ấy tác dụng lên hạt. Với một hạt có khối lượng riêng bằng nước, sức đẩy này vừa đủ, và hạt quay cùng nước. Một hạt đặc hơn cần một sức đẩy lớn hơn cho cùng vòng tròn ấy, và nó không có được. Vì vậy đường đi của nó cong ít hơn đường đi của nước, và nó xoáy dần ra ngoài. Nhìn từ trong ống, hạt đi về phía đáy.

Không có lực nào kéo hạt ra ngoài. Nếu bạn cưỡi trên rotor thì trông như thể có một lực như vậy, và cái lực tưởng như có ấy mang một cái tên, *lực li tâm*. Phương pháp được đặt tên theo nó.

::: figure fig:f7-05-tube-turning {fig=f7-05-tube-turning width=1 alt="Ba thời điểm của một ống quay quanh một trục, nhìn từ trên xuống. Một hạt bắt đầu gần trục, ở giữa ống vào thời điểm thứ hai, và gần đầu ngoài vào thời điểm thứ ba. Một đường đứt nét cho thấy đường xoắn ốc của nó. Một vòng tròn chấm cho thấy đường đi của một giọt nước."}
Một ống và một hạt ở ba thời điểm, nhìn từ trên xuống. Giọt nước ở lại trên vòng tròn của nó (đường chấm). Hạt đặc hơn thì cong ít hơn, và đường đi của nó xoáy ra ngoài (đường đứt nét). Nó đến gần cuối ống hơn. Trong một lần quay thật, ống quay hàng nghìn vòng trước khi hạt tới nơi.
:::

## Con số, từng bước một

Phải đẩy một vật mạnh đến đâu để nó ở lại trên một vòng tròn? Gia tốc của nó hướng về trục là $a = \omega^2 r$. Ở đây $r$ là khoảng cách tới trục, và $\omega$ là tốc độ góc: góc mà rotor quay được trong một giây, đếm sao cho cả một vòng là $2\pi$.

Một rotor quay 3 000 vòng trong một phút, và hạt cách trục \qty{10}{cm}.

- Trong một giây có $3000/60 = 50$ vòng.
- Tốc độ góc là $2\pi \times 50 = 314$ trong mỗi giây.
- Gia tốc là $314^2 \times 0.10 = 9870$ mét trên giây trong mỗi giây.
- Trọng lực tiêu chuẩn là \const{g_n}. Gia tốc kia lớn gấp 1 006 lần.

Vậy hạt chìm về cuối ống như thể nó đã nặng lên 1 006 lần, và nước cùng với nó cũng thế. Thương số này là con số cần có mặt trong một bài báo.

::: definition def:f7-05-relative-centrifugal-force (Lực li tâm tương đối) {lean="none: a quotient of two accelerations"}
**Lực li tâm tương đối** ở khoảng cách $r$ tới trục của một rotor là gia tốc trên vòng tròn chia cho trọng lực tiêu chuẩn:
$$ G = \frac{\omega^2 r}{\const{g_n}}. $$
Nó là một số thuần tuý. Ta viết "1 000 lần trọng lực" hoặc $1000\,g$, với chữ $g$ nghiêng, không phải chữ $\mathrm{g}$ của gam.
:::

Bạn cũng sẽ gặp chữ viết tắt RCF, và một dấu nhân trước chữ cái, như trong "$1000 \times g$". Chúng có cùng một nghĩa.

Mỗi lần bốn bước thì quá nhiều. Vì vậy ta gom những bước không bao giờ đổi vào một hằng số.

::: derivation der:f7-05-the-constant (Hằng số 0,00001118) {lean="none: unit conversion of a definition"}
Rotor được đo bằng xentimét, và tốc độ của nó được cho bằng số vòng mỗi phút. Cho rotor quay $n$ vòng trong một đơn vị thời gian. Mỗi vòng là một góc $2\pi$, nên tốc độ góc là
$$ \omega = 2\pi n. $$
Đưa nó vào định nghĩa:
$$ G = \frac{4\pi^2 n^2 r}{\const{g_n}}. $$ {#eq:f7-05-relative-force}
Bây giờ lấy một vòng trong một phút và bán kính một xentimét:
$$ \frac{4\pi^2 \times \qty{0.01}{m}}{(\qty{60}{s})^2 \times \const{g_n}} = 1.118 \times 10^{-5}. $$
Mọi rotor khác có nhiều xentimét hơn và nhiều vòng hơn. Bán kính góp mặt một lần, còn số vòng góp mặt dưới dạng bình phương.
:::

Viết bằng chữ, để bạn dùng trên giấy:

$$ \text{số lần trọng lực} = 1.118 \times 10^{-5} \times (\text{bán kính bằng cm}) \times (\text{số vòng mỗi phút})^2. $$

Kiểm lại với trường hợp ở trên: $1.118 \times 10^{-5} \times 10 \times 3000^2 = 1006$. Vẫn là con số ấy.

::: example ex:f7-05-tube-of-mud (Trở lại với ống bùn)
Ống bùn của ta quay ở mức khoảng 1 000 lần trọng lực, và các hạt phải đi qua \qty{5}{cm} nước. Trên bàn, một hạt thạch anh rộng \qty{1}{\micro m} cần 15,5 giờ cho quãng đường này (@ex:f7-05-one-grain). Nhanh hơn một nghìn lần nghĩa là 56 giây. Trong năm phút cả những hạt hẹp hơn một nửa chừng ấy cũng tới nơi, vì năm phút dài gấp 5,4 lần, và $\sqrt{5.4} = 2.3$. Vậy mọi hạt cho đến cỡ \qty{0.43}{\micro m} đều nằm trong cặn.
:::

Số vòng gấp đôi cho lực gấp bốn. Vì thế nó cho cùng một phần cặn trong một phần tư thời gian, nếu không có gì nóng lên hay vỡ ra.

Bạn giả định điều gì khi dùng con số này trong @eq:f7-05-settling-speed? Lực phải như nhau trên cả quãng đường của hạt. Nó không như nhau, vì bán kính tăng dần khi hạt đi ra ngoài. Và các hạt không được cản trở nhau. Trong một thứ súp đặc thì chúng có cản trở nhau, và mọi hạt đều chìm chậm hơn.

::: check chk:f7-05-salad
Hãy tính lực tương đối trong cái rổ vẩy rau: bán kính \qty{10}{cm}, 600 vòng mỗi phút. Nếu số vòng chỉ còn một nửa thì lực là bao nhiêu?
:::

::: check chk:f7-05-wrong-force
Một người bạn viết: "Ở 1 000 lần trọng lực, hạt nặng hơn nước, nên nó bị kéo ra ngoài." Những chữ nào sai, và bạn nói gì thay vào đó?
:::
