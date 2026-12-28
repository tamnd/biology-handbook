---
title: Có thể có bao nhiêu cây?
source: content/A1-animal-diversity/03-trees-not-ladders/07-how-many-trees.md
source_hash: "736c529d"
translator: agent:a1-ch03
reviewed_by: ""
---

Hãy đặt ba tấm thẻ lên bàn: sứa, giun, mèo. Bạn có thể nối chúng thành một cây theo bao nhiêu cách? Hãy thử trước khi đọc tiếp. Giun và mèo có thể gặp nhau trước, rồi sứa nhập vào. Hoặc sứa và giun gặp nhau trước. Hoặc sứa và mèo. Vậy là ba cây, và không có cây thứ tư. Ba lời khẳng định về quá khứ, và bằng chứng phải chọn một.

Bây giờ hãy đặt thêm tấm thẻ thứ tư, con ruồi. Giờ có bao nhiêu cây? Nhiều người nói bốn, hoặc sáu. Câu trả lời là mười lăm, và mục này cho thấy cách đếm chúng mà không bỏ sót cây nào.

## Hai quy tắc để đếm

Ta tính cái gì là một cây? Ta lấy những cây mà mỗi nút có hai nhánh và mỗi ngọn có một cái tên. Hai hình vẽ chỉ khác nhau ở các nút đã xoay là cùng một cây và được đếm một lần (@sec:read-the-animal-tree).

## Mỗi lần thêm một ngọn

Hãy bắt đầu với hai ngọn. Có một cây: cả hai treo trên một nút, và một đường ngắn, gọi là *cuống*, dẫn từ nút xuống thời gian xưa hơn.

Bây giờ ta thêm ngọn thứ ba. Phải buộc nó vào một đường nào đó của cây. Có những đường nào? Đường của ngọn thứ nhất, đường của ngọn thứ hai, và cuống. Như thế có ba chỗ, và do đó có ba cây với ba ngọn.

Hãy lấy một trong ba cây ấy và cho ngọn thứ tư nhập vào. Giờ cây có ba đường đi đến các ngọn, một đường giữa hai nút, và cuống. Như thế là năm chỗ. Mỗi cây trong ba cây có năm chỗ, nên ta được $3 \times 5 = 15$ cây với bốn ngọn. @fig:a1-03-add-a-tip vẽ tất cả.

::: figure fig:a1-03-add-a-tip {fig=a1-03-add-a-tip width=1 alt="Một hình vẽ có ba hàng, đọc từ trái sang phải. Bên trái là cây duy nhất có hai ngọn A và B; các chấm đánh số 1, 2 và 3 trên hai nhánh và trên cuống của nó cho thấy ba chỗ cho một ngọn mới. Các mũi tên dẫn đến ba cây có các ngọn A, B và C, mỗi hàng một cây. Mỗi cây này có năm chấm, cho năm chỗ của ngọn D. Bên phải mỗi cây là năm cây có bốn ngọn, tổng cộng mười lăm. Trong mỗi cây ấy, nhánh mới của D được vẽ bằng màu nhấn."}
Tất cả các cây có hai, ba và bốn ngọn: 1, 3 và 15. Các chấm đánh dấu những chỗ có thể buộc một ngọn mới. Nhánh được thêm sau cùng có màu nhấn.
:::

Hãy nhìn số chỗ: 3 cho cây có hai ngọn, 5 cho cây có ba ngọn. Mỗi ngọn mới mang đến hai đường mới: đường của chính nó, và thêm một đường nữa vì đường mà nó được buộc vào giờ bị cắt làm hai phần. Vậy số chỗ mỗi lần tăng thêm hai: 3, 5, 7, 9, và cứ thế. Để có số cây thì ta nhân.

::: example ex:a1-03-five-tips (Đếm các cây có năm ngọn)
Có 15 cây với bốn ngọn. Mỗi cây có bốn đường đến các ngọn, hai đường giữa ba nút của nó, và cuống, tức là $4 + 2 + 1 = 7$ chỗ. Vậy có $15 \times 7 = 105$ cây với năm ngọn. Viết trên một dòng: $1 \times 3 \times 5 \times 7 = 105$.
:::

Bây giờ ta viết quy tắc bằng một chữ cái. Gọi $n$ là số ngọn. Thừa số cuối cho năm ngọn là 7, và $2 \times 5 - 3 = 7$. Với bốn ngọn, thừa số cuối là $2 \times 4 - 3 = 5$. Vậy thừa số cuối là $2n - 3$.

::: proposition prop:a1-03-count-rooted-trees (Số cây có gốc)
Cho $n$ ít nhất bằng 2. Số cây có gốc với hai nhánh ở mỗi nút và $n$ ngọn có tên là
<!-- bhb:allow U003 n is a number of tips here, a count without a unit -->
$$ 1 \times 3 \times 5 \times \dots \times (2n - 3), $$ {#eq:a1-03-count}
trong đó hai hình vẽ chỉ khác nhau ở các nút đã xoay được tính là một cây.
:::

::: proof
*Hai ngọn.* Có một cây, và $2 \times 2 - 3 = 1$. Quy tắc đúng.

*Các chỗ của một cây.* Một cây có $n$ ngọn thì có $n - 1$ nút, vì mỗi lần nối hai đường thành một thì bớt đi một đường, và ta bắt đầu với $n$ đường rồi kết thúc với một đường. Bây giờ hãy đếm các đường theo đầu trên của chúng. Mỗi ngọn là đầu trên của một đường, và mỗi nút là đầu trên của một đường, trong đó đường của nút gốc là cuống. Vậy có $n + (n - 1) = 2n - 1$ đường. Có thể buộc một ngọn mới vào mỗi đường ấy.

*Những chỗ khác nhau cho những cây khác nhau.* Hãy gỡ ngọn mới ra, và bạn thấy lại cây cũ. Vậy những cây đến từ các cây cũ khác nhau thì khác nhau. Trong cùng một cây cũ, những ngọn đứng ở phía bên kia của nút mới là những ngọn ở phía trên đường bị cắt. Hai đường khác nhau có những ngọn khác nhau ở phía trên, vì nút nào cũng có hai nhánh. Vậy các cây mới cũng khác nhau.

*Không cây nào bị bỏ sót.* Hãy lấy một cây bất kì có $n + 1$ ngọn và cắt bỏ ngọn cuối cùng với nút của nó. Phần còn lại là một cây có $n$ ngọn và hai nhánh ở mỗi nút. Nếu buộc ngọn ấy trở lại đúng đường cũ, ta được lại cây của mình. Vậy mỗi cây có $n + 1$ ngọn đến từ một cây cũ và một trong các đường của nó.

*Gộp lại.* Số cây có $n + 1$ ngọn bằng $2n - 1$ lần số cây có $n$ ngọn. Và $2n - 1 = 2(n + 1) - 3$, là thừa số kế tiếp trong quy tắc. Ta bắt đầu với 1 cho hai ngọn rồi nhân với 3, với 5, với 7, và cứ thế.
:::

## Nó tăng nhanh đến đâu

| Số ngọn | Thừa số | Số cây |
| --- | --- | --- |
| 2 | 1 | 1 |
| 3 | 3 | 3 |
| 4 | 5 | 15 |
| 5 | 7 | 105 |
| 6 | 9 | 945 |
| 7 | 11 | 10 395 |
| 8 | 13 | 135 135 |
| 9 | 15 | 2 027 025 |
| 10 | 17 | 34 459 425 |
| 20 | 37 | khoảng $8.2 \times 10^{21}$ |

Năm 1978 Joseph Felsenstein tính những con số như thế cho các nhà sinh học, cả cho những cây có nút nhiều hơn hai nhánh [@felsenstein1978].

Hãy đặt hai hàng cuối cạnh nhau. Mười ngọn cho 34 triệu cây. Thêm mười ngọn nữa không làm con số tăng gấp đôi. Nó nhân con số lên hơn một trăm triệu triệu lần.

Đừng lẫn con số này với $2^{n-1}$ cách xếp hàng ở @sec:read-the-animal-tree. Với bảy ngọn, một cây vẽ được thành 64 cách xếp hàng, và 64 hình vẽ ấy nói một điều. Còn 10 395 cây của bảy ngọn là 10 395 lời khẳng định *khác nhau*.

## Điều này có nghĩa gì cho việc tìm kiếm

::: example ex:a1-03-try-them-all (Máy tính có thử hết được không?)
Cho một máy tính thử một nghìn triệu cây mỗi giây, tức là $10^9$. Với 10 ngọn nó cần $34\,459\,425 / 10^9 = 0.034$ giây. Với 20 ngọn nó cần $8.2 \times 10^{21} / 10^9 = 8.2 \times 10^{12}$ giây. Một năm có khoảng $3.2 \times 10^7$ giây, nên việc này mất khoảng $2.6 \times 10^5$ năm, tức là 260 000 năm. Cây phác thảo của chương này đại diện cho hơn một triệu loài đã đặt tên (Chương 16).
:::

Vì vậy các chương trình không thử mọi cây. Chúng lấy một cây, thay đổi nó một chút, và giữ thay đổi ấy nếu cây khớp với số liệu tốt hơn. Rồi chúng lại thay đổi nó. Một cuộc tìm kiếm kiểu này có thể dừng ở một cây tốt hơn các cây lân cận mà vẫn chưa phải cây tốt nhất. Nó giống một người đi bộ trong sương mù, đứng trên một ngọn đồi nhỏ và tưởng đó là đỉnh. Các Tập E1 và E3 kể một chương trình chấm điểm một cây như thế nào.

Con số lớn này cũng có mặt tốt. Nếu bạn nhắm mắt chọn một cây cho mười ngọn, khả năng trúng cây đúng là 1 trên 34 triệu. Bây giờ giả sử hai gene, do hai nhóm nghiên cứu đọc, cho cùng một cây cho cùng mười con vật ấy. May rủi không phải là một lời giải thích nghiêm túc cho điều đó. Vì thế sự đồng ý giữa những loại bằng chứng khác nhau có giá trị lớn đến vậy. Tập E1, Chương 3, kể điều này đã được kiểm tra với năm protein như thế nào [@penny1982].

::: check chk:a1-03-places-for-a-tip
Một cây có sáu ngọn. Nó có bao nhiêu nút, và có thể buộc ngọn thứ bảy vào bao nhiêu chỗ?
:::

::: check chk:a1-03-rows-or-trees
Hai sinh viên mỗi người vẽ một cây cho cùng bảy con vật. Hai hình vẽ trông khác nhau. Hãy nêu hai lí do có thể có.
:::

::: check chk:a1-03-one-known-pair
Bạn có năm ngọn, và bạn chắc chắn rằng hai trong số đó, mèo và người, gặp nhau trước. Còn lại bao nhiêu cây? (Hãy coi cặp ấy là một ngọn.)
:::
