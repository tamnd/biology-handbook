---
title: Khi cái đĩa đầy dần
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/01-when-the-dish-fills.md
source_hash: "8148adcd"
translator: agent:f5-ch04
reviewed_by: ""
---

Hãy thả mười cánh bèo tấm vào một đĩa nước ao. Cánh bèo là cái đĩa nhỏ màu xanh nổi trên mặt nước, vừa là lá vừa là thân. Trong vài ngày, một đĩa thứ hai nhú ra từ bên cạnh nó, tách ra và trôi đi thành một cây riêng. Không cần hạt nào. Trong phòng thí nghiệm, 39 dòng bèo tấm tăng trưởng với tốc độ từ 0,15 tới 0,52 mỗi ngày [@ziegler2015]. Ta lấy một giá trị ở giữa: khi có chỗ, mỗi cánh bèo tạo ra trung bình 0,4 cánh mới mỗi ngày.

Theo quy luật của chương trước, mười cánh bèo sẽ thành 546 sau mười ngày và gần 30 000 sau hai mươi ngày. Cái đĩa của bạn thì nhỏ. Nó có chỗ cho khoảng 200 cánh bèo xếp thành một lớp. Vậy quy luật cũ phải gãy ở đâu đó, và câu hỏi là nó gãy ra sao.

## Một quy tắc cho cái đĩa đông

Hãy coi cái đĩa là 200 chỗ. Lúc nào cánh bèo cũng có thể nảy chồi, nhưng chồi cần một chỗ trống để lớn ra. Khi đĩa có 10 cánh bèo, 190 trong số 200 chỗ còn trống, tức một phần bằng 0,95. Khi có 100 cánh bèo, một nửa số chỗ còn trống. Khi cả 200 chỗ đã có bèo, không chồi nào tìm được chỗ.

Quy tắc đơn giản nhất nói lên điều này chỉ dài một dòng. *Mỗi cánh bèo tạo ra 0,4 cánh mới mỗi ngày, nhân với phần số chỗ còn trống.* Hãy theo nó với những bước một ngày, như ở Chương 2. Bạn che các hàng dưới lại và tự điền.

| Ngày | Số cánh bèo | Phần còn trống | Cánh mới của mỗi cánh trong ngày | Cánh mới trong ngày |
|---|---|---|---|---|
| 0 | 10 | 0,950 | 0,380 | 3,8 |
| 1 | 13,8 | 0,931 | 0,372 | 5,1 |
| 2 | 18,9 | 0,905 | 0,362 | 6,9 |
| 3 | 25,8 | 0,871 | 0,348 | 9,0 |
| 4 | 34,8 | 0,826 | 0,330 | 11,5 |

Hãy đọc hai cột cuối cùng một lúc. Mỗi ngày, từng cánh bèo làm được ít hơn một chút. Cả cái đĩa lại làm được nhiều hơn, vì có thêm cánh mẹ. Hai thứ kéo về hai phía, và cả chương này nói về cuộc giằng co ấy. @fig:f5-04-dish-strip cho thấy chuyện tiếp diễn ra sao.

::: figure fig:f5-04-dish-strip {fig=f5-04-dish-strip width=1 alt="Bốn cái đĩa tròn xếp thành một hàng, chứa những đĩa xanh nhỏ, dưới mỗi đĩa có các con số. Đĩa 1: 10 cánh bèo, phần còn trống 0,95, mỗi cánh 0,38, cả đĩa 3,8. Đĩa 2: 60 cánh bèo, còn trống 0,70, mỗi cánh 0,28, cả đĩa 16,8. Đĩa 3: 140 cánh bèo, còn trống 0,30, mỗi cánh 0,12, cả đĩa 16,8. Đĩa 4: 200 cánh bèo, còn trống 0, mỗi cánh 0, cả đĩa 0."}
Quy tắc ấy trong bốn cái đĩa, mỗi đĩa 200 chỗ (hình vẽ, với các con số bịa ra). Từ trái sang phải, mỗi cánh bèo tạo ra càng lúc càng ít cánh mới. Cả đĩa tăng thêm 3,8, rồi 16,8, 16,8 và 0 cánh mỗi ngày.
:::

## Từ quy tắc tới phương trình

Bèo không đợi tới cuối ngày, nên ta viết một tốc độ. Gọi $N$ là số cánh bèo tại thời điểm $t$, $r$ là tốc độ tăng trưởng của mỗi cánh khi không chen chúc, và $K$ là số chỗ. Phần số chỗ đã có bèo là $N/K$, và phần còn trống là $1 - N/K$. Viết bằng kí hiệu, quy tắc là

$$ \frac{dN}{dt} = r\,N \left(1 - \frac{N}{K}\right). $$ {#eq:f5-04-logistic}

::: definition def:f5-04-logistic-equation (Phương trình logistic) {lean="none: a name for a kind of model; its solution is stated as a proposition later in the chapter"}
**Phương trình logistic** nói rằng một quần thể tăng với tốc độ $r N (1 - N/K)$. Tăng trưởng của mỗi cá thể bằng $r$ ở một nơi còn trống, nó giảm theo đường thẳng khi quần thể $N$ tăng, và nó bằng không ở mức $K$.
:::

@fig:f5-04-boxes vẽ cùng điều ấy thành một [[state-variable|biến trạng thái]] với một dòng và hai ảnh hưởng. Vòng ở trên đã có từ Chương 3. Vòng ở dưới là mới. Một chuỗi ảnh hưởng có đúng một dấu trừ thì kìm lại chính cái đã đẩy nó, và Chương 7, Công tắc, sẽ nói thêm về những vòng như thế.

::: figure fig:f5-04-boxes {fig=f5-04-boxes width=0.95 alt="Một sơ đồ. Một ô bo góc tên cánh bèo, N. Một mũi tên liền từ bên trái đi vào ô, ghi cánh bèo mới. Một mũi tên đứt nét có dấu cộng đi từ ô trở lại mũi tên liền và ghi thêm cánh mẹ. Một mũi tên đứt nét thứ hai có dấu trừ đi từ ô tới một vòng tròn nhỏ tên là phần còn trống, và một mũi tên đứt nét có dấu cộng đi từ vòng tròn tới mũi tên liền."}
Phương trình logistic thành ô và mũi tên. Số cánh bèo tác động lên chính dòng của nó theo hai lối. Theo lối trên, nhiều cánh bèo hơn thì nhiều chồi hơn. Theo lối dưới, nhiều cánh bèo hơn thì ít chỗ trống hơn, và vì thế ít chồi hơn.
:::

Trong sinh thái học, kiểu đi lên này gọi là [[logistic-growth>|tăng trưởng trong môi trường có giới hạn]], và $K$ mang tên [[carrying-capacity>|sức chứa của môi trường]]: số cá thể mà một nơi có thể nuôi được lâu dài. Tập L2 dạy cả hai cho các quần thể hoang dã. Ở đây ta hỏi toán học nói gì, và khi nào thì nên tin nó.

## Ba phép kiểm tra

*Đĩa trống.* Khi $N$ nhỏ hơn $K$ nhiều, dấu ngoặc gần bằng 1, và phương trình trở thành $dN/dt = rN$. Đó là [[exponential-growth>|tăng trưởng theo tiềm năng sinh học]], quy luật của Chương 3. Vậy phương trình mới giữ lại phương trình cũ cho những con số nhỏ.

*Đĩa đầy.* Khi $N = K$, dấu ngoặc bằng 0. Không gì thay đổi nữa, hôm nay cũng như mọi ngày sau.

*Đơn vị.* $N$ và $K$ là số đếm, nên $N/K$ không có đơn vị, và dấu ngoặc được phép lấy 1 trừ đi nó. Tốc độ $r$ tính bằng 1/ngày. Cả hai vế đều tính bằng cánh bèo mỗi ngày.

::: example ex:f5-04-dish-rates (Cùng một cái đĩa trong ba ngày)
Lấy $r = \qty{0.4}{d^{-1}}$ và $K = 200$. Với $N = 10$ cánh bèo, cái đĩa tăng thêm
$$ \frac{dN}{dt} = r\,N\,(1 - N/K) = \qty{3.8}{d^{-1}}, $$
tức là 3,8 cánh bèo mỗi ngày. Với 100 cánh, nó tăng thêm $0.4 \times 100 \times 0.5 = 20$ mỗi ngày. Với 180 cánh, nó tăng thêm $0.4 \times 180 \times 0.1 = 7.2$ mỗi ngày. Số lớn nhất trong ba số là số ở giữa.
:::

## Câu chuyện bỏ ra ngoài những gì

Bạn nên biết mình vừa đồng ý với điều gì. Mọi cánh bèo được tính như nhau, dù già hay non, dù ở mép đĩa hay nằm dưới một cánh khác. Một cánh bèo chịu ảnh hưởng của đám đông ngay tức khắc chứ không phải một tuần sau. Cái đĩa giữ nguyên $K$ suốt thời gian ấy. Và tăng trưởng của mỗi cánh giảm theo *đường thẳng* khi đông thêm. Không định luật nào của tự nhiên nói thế. Đó là một giả định, được chọn vì nó đơn giản nhất.

Những thảm bèo thật đúng là chậm lại khi chúng dày. Trong một thí nghiệm với bèo tấm nhỏ (*Lemna minor*) ở 23 °C, thảm bèo lớn nhanh nhất khi có khoảng 9 gam bèo khô trên mỗi mét vuông. Trên khoảng 180 gam, nó mất nhiều hơn là làm ra. Sự giảm ấy không theo đường thẳng, và những thảm mỏng cũng lớn chậm hơn [@driever2005]. Một nghiên cứu mới hơn cho thấy bèo trong thảm dày lớn chậm chủ yếu vì chúng che bóng nhau [@vonsalzen2025]. Vậy vòng ở dưới là có thật, còn đường thẳng là sự đơn giản hoá của ta. Mục sau cho thấy một sinh vật mà với nó đường thẳng gần đúng.

::: check chk:f5-04-fourth-day
Hãy đi tiếp cái bảng thêm một bước, tới ngày 5. Có bao nhiêu cánh bèo? Hãy so với một cái đĩa rộng vô tận, trong đó mỗi ngày số cánh bèo nhân với 1,4.
:::
