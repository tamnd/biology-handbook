---
title: Vừa tạo ra vừa mất đi
source: content/F5-mathematical-models-in-biology/03-rates-of-change/05-making-and-losing-at-once.md
source_hash: "604ff0c5"
translator: agent:f5-ch03
reviewed_by: ""
---

Một tế bào *Escherichia coli* đang lớn lúc nào cũng tạo ra protein, và lúc nào cũng mất protein. Một số bị cắt vụn. Số còn lại bị pha loãng: khi tế bào lớn lên và phân chia, protein của nó được chia cho hai tế bào con. Vì thế một gene vừa được bật lên không làm tế bào đầy mãi. Lượng protein của nó tăng lên rồi giữ nguyên. Lũ cò trên ruộng cũng vậy. Một phương trình đúng cho cả hai, @eq:f5-03-make-lose. Mục này xem nó nói gì về mức mà $x$ dừng lại, và về thời gian để tới đó.

## Mức cân bằng

Khi cân bằng, con số không đổi, nên vế phải bằng không. Khi ấy cái đi vào bằng cái đi ra:

$$ k = g\,x, \qquad x_\mathrm{rest} = \frac{k}{g}. $$ {#eq:f5-03-rest}

Với lũ cò, đó là 60 mỗi giờ chia cho 0,5 mỗi giờ, tức 120 con. Hãy nhớ rằng $1/g$ là thời gian lưu trung bình. Vậy mức cân bằng là *số đi vào mỗi giờ nhân với số giờ mà mỗi con ở lại*.

Cân bằng không có nghĩa là chẳng có gì xảy ra. Mỗi giờ vẫn có 60 con tới và 60 con đi. Tập A2 gọi một cơ thể giữ trạng thái bên trong của nó nhờ một thế cân bằng giữa các dòng như vậy là một ví dụ của [[homeostasis>|cân bằng nội môi]].

::: example ex:f5-03-red-cells (Mỗi giây cơ thể bạn tạo ra bao nhiêu hồng cầu?)
Một người tham chiếu có khoảng $x = 2.5 \times 10^{13}$ hồng cầu [@senderfuchs2016]. Mỗi hồng cầu sống khoảng 120 ngày, nên thời gian lưu trung bình là $\tau = \qty{120}{d}$. Con số đang ở mức cân bằng, nên số tạo ra bằng số mất đi. Từ $x = k\,\tau$ suy ra $k = x/\tau$. Tức là mỗi giây có khoảng 2,4 triệu tế bào mới.
:::

## Đường đi tới mức cân bằng

Con số đi tới mức của nó ra sao? Hãy đo từ mức cân bằng chứ không đo từ không. Gọi $y$ là khoảng cách tới mức cân bằng, $y = x - k/g$. Khi ruộng còn trống, $y = -120$: còn thiếu 120 con.

::: derivation der:f5-03-to-rest (Đường đi tới mức cân bằng) {lean="none: the steps are written out here; the proposition below has the part that Lean will check"}
*Bước 1. Viết lại phương trình cho khoảng cách.* Mức $k/g$ là một hằng số, nên $y$ và $x$ thay đổi với cùng tốc độ. Thay $x = y + k/g$ vào vế phải:
$$ \frac{dy}{dt} = k - g\left(y + \frac{k}{g}\right) = k - g\,y - k = -g\,y. $$
Dòng không đổi đã biến mất. Khoảng cách suy giảm theo những phần bằng nhau, như caffeine.

*Bước 2. Chỉ ra rằng không thể có đường cong nào khác.* Lấy một nghiệm $y$ bất kì và xét tích $y\,e^{g t}$. Đạo hàm của nó là $-g\,y\,e^{g t} + g\,y\,e^{g t} = 0$. Vậy tích này không bao giờ đổi. Tại $t = 0$, nó bằng $y_0$. Do đó $y = y_0\,e^{-g t}$ tại mọi thời điểm, kể cả khi $y$ âm hay bằng không.

*Bước 3. Trở về với con số.* Với $y_0 = x_0 - k/g$:
$$ x(t) = \frac{k}{g} + \left(x_0 - \frac{k}{g}\right) e^{-g t}. $$ {#eq:f5-03-rise}
:::

Nói bằng lời: *con số đi tới mức của nó, và khoảng cách còn lại cứ giảm một nửa rồi lại một nửa, mỗi lần mất cùng một thời gian, $\ln 2 / g$.* Với lũ cò, thời gian ấy là 1,4 giờ. Từ ruộng trống, có 60 con sau 1,4 giờ, 90 con sau 2,8 giờ và 105 con sau 4,2 giờ.

::: mechanism mech:f5-03-filling (Một con số tìm ra mức của nó như thế nào)
@fig:f5-03-filling-strip vẽ đúng bốn thời điểm này.

1. *Ruộng trống.* Cò bay tới 60 con mỗi giờ, và chưa con nào đi. Con số tăng hết tốc lực.
2. *Đã có một ít cò.* Số con tới vẫn như trước. Nhưng bây giờ, với 60 con trên ruộng, mỗi giờ có 30 con đi. Con số tăng với một nửa tốc độ.
3. *Có nhiều cò hơn.* Với 90 con, mỗi giờ có 45 con đi. Con số tăng với một phần tư tốc độ ban đầu.
4. *Hai dòng bằng nhau.* Gần 120 con, mỗi giờ có 60 con đi. Số đi bằng số tới, và con số giữ nguyên.

::: figure fig:f5-03-filling-strip {fig=f5-03-filling-strip width=1 alt="Bốn khung hình của một thửa ruộng nước có cò, mỗi con vẽ ra thay cho mười con. Trong khung nào cũng có một mũi tên cùng bề rộng đi vào từ bên trái, ghi 60. Khung a, không có con nào và không có mũi tên đi ra. Khung b, 6 con và một mũi tên mảnh đi ra ghi 30. Khung c, 9 con và một mũi tên đi ra rộng hơn ghi 45. Khung d, 12 con và một mũi tên đi ra rộng bằng mũi tên đi vào, ghi 60."}
Một con số tìm ra mức của nó. Mỗi con cò vẽ ra thay cho mười con, và bề rộng của mũi tên thay cho dòng cò tính bằng con mỗi giờ.
:::
:::

Bây giờ hãy xem thời gian ấy không phụ thuộc vào cái gì. Thời gian $\ln 2/g$ không chứa $k$. Điều này giải quyết câu hỏi thứ nhất trong phần dự đoán. Thứ ba, số cò bay tới gấp đôi, mức cân bằng là 240 thay vì 120, và con số cần *cùng một thời gian* để đi được nửa đường. @fig:f5-03-rise-to-rest so điều này với trường hợp tốc độ mất gấp đôi.

::: figure fig:f5-03-rise-to-rest {fig=f5-03-rise-to-rest width=1 alt="Hai đồ thị số cò theo giờ. Hình a: những vạch dốc ngắn, đi lên ở dưới 120 và đi xuống ở trên 120, và ba đường cong liền từ 0, 60 và 200 đều chạy tới một đường đứt nét ở 120. Hình b: ba đường cong từ không, đường liền tới 120, đường đứt nét tới 240 khi số tới gấp đôi và đường chấm tới 60 khi tốc độ bay đi gấp đôi. Một vòng tròn rỗng đánh dấu một nửa của mỗi mức: ở 1,4 giờ trên hai đường đầu và ở 0,7 giờ trên đường thứ ba."}
Đường đi tới mức cân bằng. (a) Mỗi vạch ngắn có độ dốc mà phương trình cho tại chỗ của nó. Các đường cong đi theo các vạch, từ bất kì giá trị ban đầu nào, tới 120 con. (b) Số tới gấp đôi làm mức cân bằng gấp đôi và để nguyên thời gian. Tốc độ bay đi gấp đôi làm mức cân bằng giảm một nửa và thời gian cũng giảm một nửa. Các vòng tròn đánh dấu một nửa của mỗi mức.
:::

*Tốc độ mất quyết định nhịp độ.* Một tế bào cần phản ứng nhanh thì dùng một phân tử mà nó vừa tạo ra nhanh vừa phá đi nhanh, và nó trả giá cho điều đó bằng công sức.

## Mô hình và giới hạn của nó

::: model mod:f5-03-make-lose (Tạo ra không đổi và mất đi cho mỗi cái) {lean="none: the assumptions are about living things; the mathematics is in the proposition below"}
*Giả định.* Mọi thứ đi vào với tốc độ $k$, không phụ thuộc vào số đang có và không đổi theo thời gian. Mỗi cái đang có mặt đều có cùng một tốc độ mất $g$, ở mọi tuổi và trong mọi đám đông. Con số đủ lớn để coi là trơn.

*Phương trình.* Đó là $dx/dt = k - g\,x$, với mức cân bằng $k/g$ và thời gian lưu trung bình $\tau = 1/g$.

*Chỗ nó không còn đúng.* Nó không đúng khi số đang có làm đổi dòng đi vào, như ở một tế bào giảm việc tạo một protein khi đã đủ protein ấy (Chương 7, Công tắc). Nó không đúng khi mọi thứ mất đi ở một tuổi nhất định: phần lớn hồng cầu mất đi khi đã già [@cohen2008]. Và nó không đúng với những con số nhỏ, nơi may rủi quyết định (Chương 12, Những con số nhỏ).
:::

Một mô hình đếm cò hay đếm phân tử thì không bao giờ được cho ra số âm. Với mô hình này, ta chứng minh được điều đó.

::: proposition prop:f5-03-never-negative (Con số không bao giờ xuống dưới không)
Cho $k$ lớn hơn hoặc bằng không, $g$ lớn hơn không, và $x_0$ lớn hơn hoặc bằng không. Khi đó nghiệm của $dx/dt = k - g\,x$ với $x(0) = x_0$ lớn hơn hoặc bằng không tại mọi thời điểm $t \ge 0$.
:::

::: proof
Theo @der:f5-03-to-rest, chỉ có một nghiệm, chính là nghiệm trong @eq:f5-03-rise. Hãy xếp các số hạng của nó theo $x_0$ và $k$:
$$ x(t) = x_0\,e^{-g t} + \frac{k}{g}\left(1 - e^{-g t}\right). $$
Với $t \ge 0$, hàm mũ $e^{-g t}$ nằm giữa 0 và 1, vì $g$ lớn hơn không. Vậy cả $e^{-g t}$ lẫn $1 - e^{-g t}$ đều không âm. Các số $x_0$ và $k/g$ không âm theo giả thiết. Mỗi số hạng là tích của hai số không âm, nên tổng của chúng không âm.
:::

Số hạng thứ nhất đếm những con có mặt từ đầu và còn ở lại. Số hạng thứ hai đếm những con tới sau và vẫn còn đó. Với $k = 0$, chỉ còn sự suy giảm. Với $x_0 = k/g$, các hàm mũ triệt tiêu nhau, và con số ở yên tại mức của nó.

## Một tế bào thật có làm như vậy không?

::: evidence ev:f5-03-one-cell-cycle (Một protein có đi lên tới mức của nó như phương trình nói không?)
*Câu hỏi.* Khi một gene được bật lên, lượng protein của nó trong mỗi tế bào có theo @eq:f5-03-rise với sự mất đi chỉ do tế bào lớn lên không?

*Phương pháp.* Nitzan Rosenfeld, Michael Elowitz và Uri Alon dùng tế bào *Escherichia coli* mang gene của một protein phát sáng xanh lục mà tế bào hầu như không phân giải. Họ bật gene lên rồi cứ vài phút lại đo ánh sáng và mật độ tế bào. Sự mất đi chỉ là sự pha loãng do lớn lên, nên $g$ bằng $\ln 2$ chia cho thời gian nhân đôi của tế bào, và không còn gì để chỉnh nữa [@rosenfeld2002].

*Đối chứng.* Các tác giả cũng dựng một gene bị chính sản phẩm của nó kìm lại. Bằng một hoá chất, họ có thể cắt sự điều hoà ngược này.

*Kết quả.* Ánh sáng trong mỗi tế bào lên tới một nửa mức cuối sau khoảng một lần thời gian nhân đôi, như phương trình nói. Khi có điều hoà ngược, việc ấy mất khoảng một phần năm thời gian nhân đôi, và khi cắt nó đi thì lại lâu như với gene đơn giản.

*Loại trừ.* Kết quả loại trừ ý rằng thời gian đi lên do việc tạo ra mạnh hay yếu quyết định.

*Còn bỏ ngỏ.* Ánh sáng đo được là trung bình của rất nhiều tế bào. Từng tế bào thì khác nhau, đó là câu hỏi của Chương 12.
:::

::: check chk:f5-03-rest-by-hand
Mỗi giờ có 30 người tới một phòng khám, và mỗi người ở lại trung bình 40 phút. Ở mức cân bằng, trong phòng khám có bao nhiêu người?
:::
