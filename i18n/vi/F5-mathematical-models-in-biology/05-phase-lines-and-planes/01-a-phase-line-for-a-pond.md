---
title: Đường pha cho một cái ao
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/01-a-phase-line-for-a-pond.md
source_hash: "96d1570b"
translator: agent:f5-ch05
reviewed_by: ""
---

Hãy nghĩ tới một cái ao trong vườn có ốc, được bịa ra để các con số dễ tính. Khi còn ít ốc, mỗi con thêm nửa con ốc mỗi tháng cho ao. Ốc gặm lớp màng xanh trên đá, và lớp màng ấy đủ cho 800 con. Càng nhiều ốc thì mỗi con thêm được càng ít, và ở 800 con, số sinh ra chỉ vừa bù số chết đi.

Vẽ bằng hộp và mũi tên: một hộp bo góc ghi số ốc, một mũi tên đi vào cho số sinh ra và một mũi tên đi ra cho số chết đi. Một mũi tên đứt nét có dấu trừ chạy từ số ốc trở lại số sinh ra, vì sự đông đúc kìm số con non lại. Chương 4, Giới hạn của tăng trưởng, viết câu chuyện này thành [[logistic-equation|phương trình logistic]]:
$$ \frac{dN}{dt} = r\,N \left(1 - \frac{N}{K}\right). $$ {#eq:f5-05-pond}

Ở đây $N$ là số ốc và $t$ là thời gian tính bằng tháng. Tốc độ tăng trưởng tính trên mỗi con là $r = 0.5$ mỗi tháng, và $K = 800$ là số ốc mà ao chứa được. Nói bằng lời: lượng thay đổi mỗi tháng là mức tăng của mọi con ốc, nhân với phần màng xanh còn trống. Trong chương này các chữ cái thay cho những con số trần, và lời văn bên cạnh cho biết đơn vị.

Chương 4 giải phương trình này. Chúng ta chỉ hỏi nó sáu câu.

## Hỏi về sự thay đổi, đừng hỏi lời giải

Một [[rate-equation|phương trình tốc độ]] không cho bạn biết sang năm có bao nhiêu ốc. Nó cho biết sự thay đổi ngay lúc này, nếu bạn nói bây giờ có bao nhiêu con. Vậy hãy chọn vài con số và tính sự thay đổi của mỗi số.

| Số ốc $N$ | Phần còn trống $1 - N/800$ | Thay đổi $dN/dt$, ốc mỗi tháng |
| --- | --- | --- |
| 0 | 1 | $0$ |
| 200 | 0,75 | $0.5 \times 200 \times 0.75 = 75$ |
| 400 | 0,50 | $0.5 \times 400 \times 0.50 = 100$ |
| 600 | 0,25 | $0.5 \times 600 \times 0.25 = 75$ |
| 800 | 0 | $0$ |
| 1 000 | $-0.25$ | $0.5 \times 1000 \times (-0.25) = -125$ |

Hãy che cột cuối và tự điền nó một lần. Rồi vẽ nó, với $N$ sang phải và sự thay đổi lên trên. Trên đồ thị này không có thời gian. Nó cho thấy con số thay đổi nhanh đến đâu, ứng với mỗi con số có thể có.

## Biến đồ thị thành mũi tên

Bây giờ chỉ đọc dấu thôi. Nơi đường cong nằm trên số không, số ốc tăng, nên hãy vẽ một mũi tên sang phải. Nơi nó nằm dưới số không, số ốc giảm, nên hãy vẽ một mũi tên sang trái. Nơi đường cong bằng không, chẳng có gì thay đổi, nên hãy vẽ một vòng tròn. @fig:f5-05-phase-line làm việc này trong ba bức tranh.

::: figure fig:f5-05-phase-line {fig=f5-05-phase-line width=1 alt="Ba phần hình nằm trên cùng một trục từ 0 tới 1 000 con ốc. Phần a: sáu chấm ở 0, 75, 100, 75, 0 và âm 125 con ốc mỗi tháng, trên một hình vòm. Phần b: hình vòm nằm trên số không giữa 0 và 800, nơi có dấu cộng, và nằm dưới số không sau 800, nơi có dấu trừ. Phần c: một đường nằm ngang với một vòng tròn rỗng ở 0, các mũi tên sang phải tới một vòng tròn đặc ở 800, và một mũi tên sang trái từ 1 000."}
Từ một phương trình tới một đường pha, cho cái ao bịa ra. (a) Sáu đáp số của bảng. (b) Chỉ dấu là quan trọng. (c) Các mũi tên cho thấy số ốc đi về phía nào theo thời gian.
:::

::: definition def:f5-05-phase-line (Đường pha) {lean="none: a name for a drawing"}
**Đường pha** là một trục mang mọi giá trị có thể có của một biến trạng thái. Một vòng tròn đánh dấu mỗi giá trị mà ở đó tốc độ thay đổi bằng không, và các mũi tên cho thấy trạng thái đi theo hướng nào theo thời gian.
:::

"Pha" là một từ cũ chỉ trạng thái của một vật, như trong các pha của mặt trăng. [[state-variable|Biến trạng thái]] là con số mà mô hình đi theo, ở đây là số ốc.

Một vòng tròn đánh dấu một [[fixed-point|điểm bất động]]: một trạng thái mà quy tắc không làm thay đổi. Chương 2, Những bước rời rạc, đã gặp điểm bất động của các quy tắc theo bước, còn ở đây điều kiện là $dN/dt = 0$. Các mũi tên ở hai bên số 800 đều chỉ về nó. Một điểm như thế gọi là *ổn định*, và ta tô đặc vòng tròn. Mũi tên bên cạnh số 0 chỉ ra xa nó. Một điểm như thế gọi là *không ổn định*, và ta để vòng tròn rỗng.

Đường thẳng này cho bạn biết gì? Từ 5 con ốc, con số leo lên tới 800. Từ 1 000 nó giảm xuống 800. Nó leo nhanh nhất ở khoảng giữa, nơi hình vòm cao nhất, tại 400. Bạn biết kết cục của từng câu chuyện, mà chưa giải gì cả.

::: example ex:f5-05-read-the-pond (Hai điểm xuất phát trên một đường)
*Bắt đầu với 100 con ốc.* Sự thay đổi là $0.5 \times 100 \times (1 - 100/800) = 43.75$, khoảng 44 con ốc mỗi tháng. Nó lớn hơn không, nên con số tăng. Nó đi tiếp tới 800.

*Bắt đầu với 0.* Sự thay đổi bằng 0. Ao trống thì vẫn trống, vì ốc sinh ra từ ốc.
:::

## Một đường thẳng không có lối quay về

Có một điều mà cái ao không làm được: dao động lên xuống quanh 800.

::: proposition prop:f5-05-no-turn (Một con số, một hướng) {lean="none: a short argument in the text; the theorem on unique solutions behind it is in Mathematics 3.0, Volume N4"}
Giả sử tốc độ thay đổi của $N$ là một hàm số liên tục của $N$ và không phụ thuộc vào điều gì khác. Khi ấy một nghiệm đã rời giá trị $N_1$ và đi lên thì không bao giờ trở lại $N_1$, và điều tương tự đúng khi nó đi xuống.
:::

*Vì sao.* Giả sử con số đi lên qua một giá trị rồi về sau đi xuống qua đúng giá trị ấy. Trên đường đi lên, tốc độ ở đó không thể dưới không, và trên đường đi xuống, nó không thể trên không. Nhưng tốc độ gắn với giá trị, không gắn với ngày. Vậy nó bằng không ở đó, cho giá trị này và cho mọi giá trị gần nó mà con số đã đi qua hai lần. Nơi tốc độ bằng không trên cả một đoạn giá trị, không có gì di chuyển. Vậy là không có đường đi lên nào cả.

Lập luận này có những điều kiện, và chúng hữu ích. Nếu một cái ao dao động lên xuống thật, thì một trong các điều kiện đã bị phá vỡ. Có thể tốc độ phụ thuộc vào mùa, hoặc vào con số của tháng trước, hoặc vào một con số thứ hai như lượng màng xanh. Chương 8, Nhịp điệu, bắt đầu từ đó.

Đường pha cũng bỏ qua một điều: đồng hồ. Nó cho thấy trạng thái đi về đâu, không cho biết khi nào tới nơi.

::: check chk:f5-05-warden
Trên một cánh đồng, mỗi giờ có 30 con cò bay tới, và mỗi con cò trên đồng bay đi với tốc độ 0,2 mỗi giờ, nên $\frac{dN}{dt} = 30 - 0.2\,N$. Hãy tính sự thay đổi ở 100, 150 và 200 con. Vẽ đường pha. Có điểm bất động ổn định nào không?
:::

::: check chk:f5-05-which-way
Một đường pha có các điểm bất động ở 0, 20 và 90, và các mũi tên giữa chúng chỉ sang trái, rồi sang phải, rồi sang trái sau 90. Điểm nào ổn định? Điểm xuất phát 19 đi về đâu?
:::
