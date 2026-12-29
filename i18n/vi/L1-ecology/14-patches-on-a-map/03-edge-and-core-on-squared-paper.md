---
title: Vùng rìa và vùng lõi trên giấy kẻ ô vuông
source: content/L1-ecology/14-patches-on-a-map/03-edge-and-core-on-squared-paper.md
source_hash: "e3522b9c"
translator: agent:l1-ch14
reviewed_by: ""
---

Hãy lấy một tờ giấy kẻ ô vuông và vẽ một hình vuông 10 nhân 10 ô. Đây là khu rừng của bạn. Bây giờ hãy tô hàng ô ngoài cùng ở cả bốn phía. Các ô được tô là phần đất trong tầm ảnh hưởng của rìa. Hãy đếm các ô còn trắng: 8 hàng, mỗi hàng 8 ô, tức là 64 trong 100.

Vẽ khu rừng thứ hai 4 nhân 4 ô, và tô hàng ngoài cùng theo cùng cách. Chỉ 4 trong 16 ô còn trắng. Bây giờ phần viền chiếm ba phần tư khu rừng.

::: definition def:l1-14-core (Vùng lõi) {lean="none: a definition of life science with no formal content"}
**Vùng lõi** của một mảnh là phần nằm cách mọi rìa xa hơn tầm ảnh hưởng của một hiệu ứng rìa đã chọn.
:::

Một mảnh có một vùng lõi đối với gió và một vùng lõi khác đối với một con chim nhút nhát. Bạn phải nói mình dùng khoảng cách nào thì mới đo được vùng lõi.

## Một bảng tính bằng tay

Cho cạnh của một ô bằng tầm ảnh hưởng của rìa, chẳng hạn 100 m. Hãy tự điền bảng trước khi đọc cột cuối cùng.

| Cạnh của hình vuông | Diện tích | Số ô trắng | Tổng số ô | Phần là vùng lõi |
| --- | --- | --- | --- | --- |
| 2 ô, 200 m | 4 ha | 0 | 4 | 0 |
| 3 ô, 300 m | 9 ha | 1 | 9 | 0,11 |
| 4 ô, 400 m | 16 ha | 4 | 16 | 0,25 |
| 10 ô, 1 km | 100 ha | 64 | 100 | 0,64 |
| 20 ô, 2 km | 400 ha | 324 | 400 | 0,81 |

Phần viền lấy đi một ô ở mỗi đầu của một hàng, nên một hàng dài $n$ ô còn lại $n - 2$. Với các cột cũng vậy. Điều này viết được cho cạnh bất kì và tầm ảnh hưởng bất kì.

::: proposition prop:l1-14-core-of-a-square (Vùng lõi của một mảnh vuông)
Một mảnh hình vuông có cạnh $a$. Một hiệu ứng rìa vào sâu một khoảng $d$ từ mỗi phía. Giả sử $d > 0$ và $a \ge 2d$. Khi đó phần của mảnh là vùng lõi bằng
$$ c = \left(1 - \frac{2d}{a}\right)^2, $$
và phần này tăng khi $a$ tăng còn $d$ giữ nguyên.

::: proof
Vùng lõi là một hình vuông nằm bên trong mảnh. Mỗi cạnh của nó là $a - 2d$, vì ở cả hai đầu đều mất một dải rộng $d$, và $a - 2d$ không âm. Diện tích của nó là $(a - 2d)^2$ và diện tích của mảnh là $a^2$. Vậy phần ấy là $(a-2d)^2/a^2 = (1 - 2d/a)^2$.

Bây giờ cho $a$ tăng. Khi đó $2d/a$ nhỏ đi, nên $1 - 2d/a$ lớn lên. Số này không bao giờ nhỏ hơn 0, vì $a \ge 2d$. Bình phương của một số không âm tăng khi số ấy tăng. Vậy $c$ tăng.
:::
:::

Hãy kiểm hai đầu. Khi $a = 2d$, hai dải gặp nhau ở giữa, và $c = 0$. Khi $a$ lớn gấp nhiều lần $d$, $2d/a$ gần bằng 0, và $c$ gần bằng 1. Vậy một mảnh lớn gần như toàn là vùng lõi, nhưng không mảnh nào có rìa mà lại là vùng lõi ở khắp nơi.

::: example ex:l1-14-three-sizes (Ba cỡ của thí nghiệm)
Hãy lấy các ô vuông ở phía bắc Manaus với tầm ảnh hưởng 100 m, nơi mức tăng mạnh của số cây chết dừng lại.

- 1 hecta có cạnh 100 m. Cạnh này nhỏ hơn hai lần tầm ảnh hưởng, nên không có vùng lõi. Quy tắc không dùng được ở đây, và câu trả lời là 0, đọc từ hình vẽ.
- 10 hecta có cạnh 316 m. Khi đó $c = (1 - 200/316)^2 = 0.135$. Vùng lõi rộng 1,35 hecta.
- 100 hecta có cạnh 1 000 m, và $c = (1 - 200/1000)^2 = 0.64$. Vùng lõi rộng 64 hecta.

Mảnh lớn có diện tích gấp mười lần mảnh vừa, và vùng lõi gấp 47 lần. Đây là lời đáp cho câu thứ nhất trong phần tiên đoán của bạn.
:::

@fig:l1-14-core-squares vẽ chính những hình vuông ấy và đường cong của quy tắc.

::: figure fig:l1-14-core-squares {fig=l1-14-core-squares width=1 alt="Hai ô hình. Ô a cho thấy ba hình vuông vẽ cùng một tỉ lệ bên cạnh một thước 500 mét. Hình vuông 1 hecta toàn màu nhạt. Hình vuông 10 hecta màu nhạt với một hình vuông nhỏ màu đậm ở giữa. Hình vuông 100 hecta có viền nhạt và phần giữa lớn màu đậm. Ô b cho thấy đường cong của phần là vùng lõi theo cạnh của hình vuông từ 0 đến 3 kilômét. Nó bằng 0 cho tới cạnh 0,2 kilômét, rồi tăng nhanh, qua 0,64 ở 1 kilômét và thoải dần ở dưới mức 1. Ba chấm đánh dấu ba hình vuông."}
(a) Vùng rìa (nhạt) và vùng lõi (đậm) trong các hình vuông 1, 10 và 100 hecta, với tầm ảnh hưởng 100 m. (b) Phần là vùng lõi, theo quy tắc trong @prop:l1-14-core-of-a-square. Các chấm là ba hình vuông của (a).
:::

## Quy tắc bỏ qua điều gì

Phép chứng minh nói về hình vuông và khoảng cách, và nó chắc chắn. Một khu rừng có giống hình vẽ hay không là một câu hỏi khác, mỗi lần phải thử lại.

- Một hiệu ứng rìa có thật không dừng ở một đường kẻ. Nó nhạt dần, và tầm ảnh hưởng $d$ là một chỗ cắt mà ta chọn trên một đường cong thoải.
- Nền bao quanh thay đổi. Khi rừng non che kín phía bên, $d$ nhỏ đi, và vùng lõi trở lại.
- Một góc nhận gió và nắng từ hai phía. Trong khu rừng gần Manaus, những ô có từ hai rìa trở lên ở gần đúng là chịu hiệu ứng mạnh hơn [@laurance2007].
- Vùng lõi là nơi một hiệu ứng không tới được. Một mảnh có thể có 1,35 hecta vùng lõi mà vẫn quá nhỏ cho một đôi chim.

::: lab lab:l1-14-edge-and-core (Cắt một khu rừng mà không mất cây nào) {kind=home kit=kitchen hazard=1 minutes=45 days=1 replicates=5 people=none control="tờ giấy 20 nhân 20 ô chưa cắt, đếm theo cùng một quy tắc"}
*Câu hỏi.* Một khu rừng mất bao nhiêu vùng lõi khi một con đường hay một thửa ruộng cắt qua nó, dù gần như không ô rừng nào bị lấy đi?

*Bạn cần.* Giấy kẻ ô vuông, một cây bút chì, một cái thước, kéo và một đồng xu.

*Dự đoán của bạn.* Một nhát cắt mảnh đi qua giữa một khu rừng 20 nhân 20 ô. Hãy ghi phần vùng lõi mà bạn nghĩ sẽ mất: khoảng 5, 10 hay 30 phần trăm.

::: safety
Cắt về phía xa các ngón tay, và khi đưa kéo cho người khác thì đưa phần tay cầm trước. Trẻ nhỏ chỉ cắt khi có người lớn ở bên cạnh. Cả bài thực hành làm ở bàn. Đừng đo dọc theo một con đường thật.
:::

*Các bước.*

1. Vẽ một khu rừng vuông 20 nhân 20 ô. Một ô thay cho 100 m nhân 100 m. Tô hàng ngoài cùng ở cả bốn phía và đếm số ô trắng. Đây là đối chứng: 324.
2. Vẽ lại khu rừng ấy và cắt tờ giấy thành hai nửa 10 nhân 20 ô. Tô hàng ngoài cùng của mỗi nửa và đếm số ô trắng của cả hai.
3. Cắt đôi mỗi nửa một lần nữa, để có bốn hình vuông 10 nhân 10. Tô và đếm.
4. Bây giờ để may rủi chọn nhát cắt. Vẽ năm khu rừng mới. Cắt mỗi khu ba nhát. Với mỗi nhát, tung đồng xu: ngửa là cắt dọc, sấp là cắt ngang. Nhắm mắt và đặt bút chì lên tờ giấy để chọn đường kẻ. Tô và đếm.

*Bạn sẽ thấy gì.* Hai nửa có $2 \times 8 \times 18 = 288$ ô trắng. Bốn hình vuông có $4 \times 64 = 256$. Vậy một nhát cắt mảnh lấy đi 36 trong 324 ô, tức 11 phần trăm vùng lõi, mà trên bản đồ không mất chút rừng nào. Ba nhát cắt ngẫu nhiên cho kết quả tản hơn, vì một nhát cắt gần rìa cũ tạo ra một dải hẹp không có vùng lõi.

*Điều có thể sai.* Bạn đếm cả ô, nên tầm ảnh hưởng nửa ô không dùng được. Hãy thử với ô 50 m và phần viền hai ô. Câu trả lời phải giữ nguyên.
:::

::: check chk:l1-14-one-or-ten
Với tầm ảnh hưởng 100 m, bên nào có nhiều vùng lõi hơn: một hình vuông 100 hecta, hay mười hình vuông mỗi hình 10 hecta? Nhiều hơn mấy lần?
:::
