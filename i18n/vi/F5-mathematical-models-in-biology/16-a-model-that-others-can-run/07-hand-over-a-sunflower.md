---
title: Bàn giao một cây hướng dương
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/07-hand-over-a-sunflower.md
source_hash: "5e80a9b5"
translator: agent:f5-ch16
reviewed_by: ""
---

Một cây hướng dương vào tháng Sáu mỗi ngày cao thêm năm xentimét, và đến tháng Tám thì ngừng. *Vì sao nó ngừng?* Đường cong của Reed và Holland không nói. Nó nói khi nào, và cao bao nhiêu. Đây là dự án cuối cùng của tập sách, và bạn tự làm tất cả: hỏi, vẽ, giải, khớp, nghi ngờ và bàn giao. Tờ giấy bạn giữ lại từ Chương 1, Mô hình dùng để làm gì, cũng dùng được. Khi ấy hãy đi qua cùng các bước này với các ô của riêng bạn.

:::: lab lab:f5-16-hand-over-a-sunflower (Dựng, kiểm tra, khớp và bàn giao) {kind=data data=sunflower-1919 minutes=180}
*Câu hỏi.* Bạn có dựng được một mô hình nhỏ về một cây hướng dương đang lớn, sao cho một người lạ chỉ nhìn tờ giấy của bạn mà chạy ra cùng ba chữ số không?

*Dự đoán của bạn.* Người lạ sẽ hỏi về dòng nào trên tờ giấy trước tiên? Hãy viết ra rồi dán kín trong phong bì.

*Bạn cần.* Mười hai chiều cao của @tbl:f5-16-rebuild, giấy kẻ ô, một máy tính bỏ túi có $\ln$ và $\mathrm{e}^x$, và một người bạn.

*Các bước.*

1. *Hỏi.* Viết câu hỏi lên đầu tờ giấy: chiều cao trung bình của các cây hướng dương trên một cánh đồng thay đổi thế nào trong một mùa hè?
2. *Vẽ.* Một ô, $h$. Một mũi tên liền đi vào ô, *lớn lên*. Một mũi tên đứt nét có dấu cộng từ ô đến mũi tên lớn lên, vì cây to hơn thì nhiều lá hơn. Một mũi tên đứt nét có dấu trừ, vì cây gần đến chiều cao cuối cùng thì lớn ít đi.
3. *Viết quy tắc.* Đó là @eq:f5-16-growth-rule. Kiểm tra đơn vị, và kiểm tra hai đầu: quy tắc nói gì khi $h$ nhỏ, và nói gì khi $h = H$?
4. *Chọn $H$.* Nó phải nằm trên mọi chiều cao mà bạn muốn dùng. Lúc đầu hãy lấy \qty{261}{cm}. Sau này bạn thử các số khác.
5. *Tìm $r$ từ hai hàng.* Tính $\ln \bigl( h/(H-h) \bigr)$ cho ngày 14 và ngày 56. Trên đường cong logistic, đại lượng này đi lên theo đường thẳng, mỗi ngày thêm $r$.
6. *Tìm điểm giữa.* Đường thẳng đi qua số không vào ngày $t_{1/2}$.
7. *Chạy nó.* Tính mười hai chiều cao bằng công thức đóng, và vẽ đường cong qua các chấm trên giấy kẻ ô.
8. *Nghi ngờ nó.* Viết hiệu số đo được trừ tính được cho từng ngày. Hãy nhìn các dấu trước khi nhìn độ lớn.
9. *Thử một $H$ khác.* Làm lại các bước 5 đến 8 với 258 và với 264. Số nào trong ba số cho tổng bình phương các hiệu nhỏ nhất?
10. *Bàn giao nó.* Điền tờ giấy của @tbl:f5-16-sheet. Đưa tờ giấy cho người bạn và im lặng. Viết lại mọi câu hỏi mà bạn nghe thấy.

*Điều gì có thể sai.* Các chiều cao là trung bình của 58 cây. Trung bình của nhiều đường chữ S bắt đầu vào những lúc khác nhau thì thoải hơn đường của một cây. Và hai hàng quyết định $r$ của bạn, nên một sự tình cờ vào một trong hai ngày ấy sẽ đi vào mô hình.

*Tiếp theo.* Hãy hỏi người bạn chiều cao vào ngày 28. Nếu nó không giống của bạn, hãy cùng nhau tìm dòng đầu tiên mà hai người khác nhau.
::::

## Chúng tôi đã tìm thấy gì

Hãy làm xong việc rồi mới đọc phần này.

::: example ex:f5-16-fit-by-hand (Hai hàng cho ra đường cong)
Lấy $H = \qty{261}{cm}$. Vào ngày 14 chiều cao là 36,36, nên $\ln(36.36/224.64) = -1.821$. Vào ngày 56 nó là 228,30, nên $\ln(228.30/32.70) = 1.943$. Đường thẳng đi lên $1.943 + 1.821 = 3.764$ trong 42 ngày, vậy
$$ r = \frac{3.764}{\qty{42}{d}} = \qty{0.0896}{d^{-1}}. $$
Chúng ta làm tròn thành 0,090 mỗi ngày. Từ $-1.821$ vào ngày 14 đến số không mất $1.821/0.0896 = 20.3$ ngày, nên $t_{1/2}$ là ngày 34,3.
:::

Hãy chạy đường cong với $H = 261$, $r = 0.090$ và $t_{1/2} = 34.3$. Từ ngày 7 đến ngày 42 nó cho 20,6; 36,2; 60,6; 94,5; 134,6 và 174,0 xentimét. Từ ngày 49 đến ngày 84 nó cho 206,1; 228,6; 242,7; 250,9; 255,5 và 258,1. Các hiệu, đo được trừ tính được, là $-2.7$; 0,2; 7,2; 3,6; $-3.6$; $-4.5$; $-0.6$; $-0.3$; 4,4; $-0.4$; $-1.7$ và $-3.6$.

Bình phương của chúng cộng lại thành 141. Với đường cong năm 1919, tổng ấy là 340. Vậy theo thước đo này, buổi chiều của bạn đã thắng đường cong được in. Một máy tính dò cả ba hằng số thì đến được 127, với $H = 261.0$, $r = 0.0877$ và $t_{1/2} = 34.3$. Phương pháp của Chương 14, Khớp mô hình với dữ liệu, làm việc này.

Còn sự nghi ngờ thì sao? Các dấu đi thành từng nhóm: trên đường cong vào ngày 21 và 28, dưới nó từ ngày 35 đến ngày 56. Đường cong logistic là một mô tả ngắn và tốt về những cây này, và nó không phải là toàn bộ sự thật về chúng. Năm 1940, Willy Feller cho thấy những đường chữ S khác có ba hằng số cũng khớp tốt như thế với loại dữ liệu này [@feller1940].

## Một đường cong, hai câu chuyện

Bây giờ hãy hỏi lại vì sao cây ngừng lớn. Trong hình vẽ của bạn, *kích thước* làm nó ngừng: một mũi tên đứt nét có dấu trừ dẫn từ ô đến sự lớn lên. Nhưng Reed và Holland báo một điều khác về các cây của họ. Cây bắt đầu lớn chậm lại vào lúc nụ hoa thành hình, và ngừng hẳn sau khi đầu hoa được thụ phấn [@reed1919]. Vậy đây là một đối thủ. Trong câu chuyện này cây đi theo một *đồng hồ*, và kích thước của nó không liên quan gì đến việc ngừng:
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{r \, h}{1 + \mathrm{e}^{\,r (t - t_{1/2})}}. $$ {#eq:f5-16-clock}
Đầu mùa hè, luỹ thừa của e nhỏ, và cây lớn thêm $r\,h$. Cuối mùa hè, sự lớn lên tắt dần, dù cây cao bao nhiêu.

Câu chuyện nào khớp tốt hơn? Không câu nào. Chúng cho *cùng một đường cong*, đến chữ số cuối cùng. Trên đường cong của @eq:f5-16-growth-rule, chiều cao là $h = H/(1 + \mathrm{e}^{-r(t - t_{1/2})})$. Hãy tính cái phanh cho chiều cao này. Rồi nhân cả trên và dưới với $\mathrm{e}^{\,r(t - t_{1/2})}$:
$$ 1 - \frac{h}{H} = \frac{\mathrm{e}^{-r(t - t_{1/2})}}{1 + \mathrm{e}^{-r(t - t_{1/2})}} = \frac{1}{1 + \mathrm{e}^{\,r(t - t_{1/2})}}. $$ {#eq:f5-16-same-brake}
Cái phanh phụ thuộc kích thước và cái phanh phụ thuộc thời gian bằng nhau vào mọi lúc của mùa hè này. Không con số nào trong bảng phân xử được giữa hai câu chuyện.

Vậy hãy quấy rầy các cây. Giả sử một tuần lạnh sau ngày 35 làm ngừng mọi sự lớn lên. @fig:f5-16-one-curve-two-stories cho thấy mỗi câu chuyện dự báo gì.

::: figure fig:f5-16-one-curve-two-stories {fig=f5-16-one-curve-two-stories width=1 alt="Bên trái, hai sơ đồ. a, kích thước hãm lại: một ô h với một mũi tên liền tên là lớn lên đi vào, một mũi tên đứt nét có dấu cộng và một mũi tên đứt nét có dấu trừ từ ô đến sự lớn lên. b, đồng hồ hãm lại: vẫn ô ấy và mũi tên dấu cộng ấy, còn mũi tên dấu trừ đi ra từ một chiếc đồng hồ nhỏ. Bên phải, khung c: chiều cao tính bằng xentimét theo số ngày từ 0 đến 100. Hai đường chạy cùng nhau đến 135 vào ngày 35 và nằm ngang đến ngày 42. Rồi đường liền tên là kích thước lên đến khoảng 260, còn đường đứt nét tên là đồng hồ lên đến khoảng 201."}
Hai câu chuyện mà không mùa hè yên ổn nào phân biệt được. (c) Một quãng ngừng lớn từ ngày 35 đến ngày 42 tách chúng ra. Tính với các hằng số của mục này, không phải đo.
:::

Nếu kích thước là cái phanh, cây dừng ở 134,6 xentimét trong một tuần, đi tiếp từ chỗ ấy, và vẫn đến 261. Nếu đồng hồ là cái phanh, nó vẫn chạy trong tuần lạnh. Cây mất phần lớn lên của tuần đó và không bao giờ lấy lại được.

::: example ex:f5-16-lost-week (Mất bao nhiêu?)
Trong câu chuyện đồng hồ, cứ mỗi khoảng thời gian chiều cao lại được nhân với cùng một thừa số, có ngừng trước đó hay không. Trong tuần bị mất, lẽ ra nó đi từ 134,6 đến 174,0, nên từ đó về sau cây chỉ còn $134.6/174.0 = 0.774$ chiều cao lẽ ra phải có. Cây kết thúc ở $0.774 \times 261 = 202$ xentimét. Hai câu chuyện khác nhau 59 xentimét, và bạn thấy được điều đó bằng một cây thước.
:::

Chúng tôi không biết phép đo nào như thế trên các cây này, và chúng tôi chưa tìm trong toàn bộ tài liệu. Cũng có một cái bẫy: cái lạnh có thể làm ngừng cả đồng hồ lẫn thân cây. Khi ấy cây sẽ đến 261 dù bên trong có đồng hồ, và bạn sẽ cảm ơn nhầm câu chuyện. Một thí nghiệm tốt cũng nhìn vào nụ hoa trong tuần lạnh.

## Tờ giấy

Đây là tờ bàn giao cho cây hướng dương, phiên bản `2.0`. Nó có bảy dòng.

| Dòng | Ở đó ghi gì |
| --- | --- |
| Câu hỏi và hình vẽ | Chiều cao trung bình của 58 cây hướng dương trên một cánh đồng thay đổi thế nào trong một mùa hè? Một ô $h$, sự lớn lên đi vào, kích thước vừa đẩy vừa hãm nó. Không dùng cho: một cây riêng lẻ, hay lí do cây ngừng lớn |
| Quy tắc | $\mathrm{d}h/\mathrm{d}t = r\,h\,(1 - h/H)$ |
| Biến trạng thái | $h$, chiều cao trung bình tính từ vạch mực, bằng cm. Vào ngày 0: 11,4 cm, lấy từ đường cong; các cây có 10 cm |
| Tham số | $r = 0.090$ mỗi ngày và $H = 261$ cm, cả hai khớp bằng tay với Bảng 1 của Reed và Holland (1919), các hàng ngày 14 và ngày 56 |
| Cách tính | công thức đóng; cả Runge-Kutta với bước 1 ngày, và nửa bước cho cùng bốn chữ số |
| Giá trị kiểm tra | tốc độ lúc đầu 0,981 cm mỗi ngày; 20,6 cm vào ngày 7; 94,5 cm vào ngày 28; 228,6 cm vào ngày 56 |
| Quyền và nơi chốn | CC0; phiên bản `2.0`, có phiên bản `1.0` bên cạnh; dữ liệu: `sunflower-1919`; địa chỉ của kho lưu trữ |

: Một tờ giấy đủ cho người lạ chạy mô hình. {#tbl:f5-16-sheet}

Phiên bản `1.0` là đường cong năm 1919 với $H = 254.5$. Bản mới cho những chiều cao khác, nên phần đầu của con số tăng lên. Và hãy nhìn lại dòng đầu: nó nói mô hình *không* dùng để làm gì.

::: check chk:f5-16-does-it-pass
Người bạn chạy tờ giấy và báo 0,981 xentimét mỗi ngày ở lúc đầu và 90,0 xentimét vào ngày 28. Hai người nói với nhau về dòng nào của tờ giấy, và người bạn có lẽ đã làm gì?
:::

::: check chk:f5-16-second-pause
Giả sử quãng ngừng đến trong tuần sau ngày 70 chứ không phải sau ngày 35. Vì sao đây là một tuần tồi để phân biệt hai câu chuyện?
:::

Mô hình của bạn đã lên đường. Những mô hình cỡ khác cũng đi con đường ấy, và không phải cái nào cũng vừa một tờ giấy.
