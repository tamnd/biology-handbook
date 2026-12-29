---
title: Một protein, một khối lượng
source: content/M1-proteins-and-enzymes/01-proteins-do-most-of-the-work/02-one-protein-one-mass.md
source_hash: "c86ac319"
translator: agent:m1-ch01
reviewed_by: ""
---

Một giọt máu cũ trên khăn có màu nâu. Gỉ sắt cũng vậy, và cả hai đều có sắt. Sắt của máu nằm trong haemoglobin, trong một phân tử nhỏ và phẳng gọi là haem. Lượng sắt ấy ít. Vào thế kỉ mười chín Gustav Hüfner tìm thấy khoảng 0,34 gam sắt trong 100 gam haemoglobin khô của bò [@lavrinenko2025].

Con số nhỏ này là chỗ bám tốt đầu tiên để biết kích thước của một protein. Nó chỉ cần một ý: nguyên tử luôn đi theo số nguyên.

## Sắt nói gì

Giả sử một phân tử haemoglobin giữ một nguyên tử sắt. Nó không thể giữ ít hơn một, nếu không thì nó đã không là haemoglobin. Khi đó một mol haemoglobin giữ một mol sắt, và bạn biết khối lượng của chừng ấy sắt: \qty{55.85}{g}. Lượng sắt này là 0,34 phần trăm của toàn bộ.

::: example ex:m1-01-mass-from-iron (Khối lượng nhỏ nhất có thể có)
Tỉ lệ sắt là $0.34/100 = 0.0034$. Vậy khối lượng protein đi cùng một mol sắt là
$$ \frac{\qty{55.85}{g/mol}}{0.0034} = \qty{16426}{g/mol}. $$
Ta chỉ nên giữ hai hoặc ba chữ số, vì số 0,34 chỉ có hai: khoảng \qty{16400}{g/mol}. Một giá trị tốt hơn cho tỉ lệ sắt, 0,335 phần trăm, cho \qty{16700}{g/mol}. Về sau người ta dùng con số này [@lavrinenko2025].
:::

Đây là khối lượng nhỏ nhất, chưa phải là khối lượng thật. Một phân tử có hai nguyên tử sắt sẽ nặng gấp đôi và vẫn có đúng 0,34 phần trăm ấy. Tỉ lệ sắt cho phép 16 700, 33 400, 50 100, 66 800 và cứ thế, không có gì ở giữa (@fig:m1-01-iron). Số nào đúng? Sắt không thể cho biết.

::: figure fig:m1-01-iron {fig=m1-01-iron width=1 alt="Bên trái là bốn hình vẽ của một phân tử có một, hai, ba và bốn chấm sắt sẫm màu, mỗi hình là một bội số của cùng một mẩu. Bên phải là một biểu đồ với số nguyên tử sắt trên trục ngang và khối lượng mol tính bằng nghìn gam trên mol trên trục đứng. Bốn điểm nằm ở 16,7, 33,4, 50,1 và 66,8. Một đường ngang đứt nét ở 67, ghi là khối lượng từ áp suất thẩm thấu, đi qua điểm của bốn nguyên tử sắt."}
Điều mà sắt cho phép, và điều mà phương pháp thứ hai nói. Mỗi điểm có cùng tỉ lệ sắt, 0,335 phần trăm. Đường đứt nét là khối lượng mà Gilbert Adair tìm được từ áp suất thẩm thấu. Các mẩu bên trái là kí hiệu chứ không phải hình dạng thật.
:::

Trong vài thập niên nhiều nhà hoá học chọn câu trả lời nhỏ nhất. Một nguyên tử sắt, một phân tử: đó là cách hiểu giản dị nhất [@lavrinenko2025]. Điều còn thiếu là một phương pháp đếm được số phân tử.

## Một phương pháp biết đếm

Bạn đã gặp một phương pháp như thế trong Tập C1. Hãy đặt một dung dịch sau một bức vách cho nước đi qua và giữ lại các phân tử hoà tan. Nước đi vào cho đến khi áp suất bên trong chặn nó lại. Áp suất thẩm thấu này tuân theo một định luật (@law:vant-hoff):
$$ \Pi = c\,R\,T. $$
Ở đây $\Pi$ là áp suất, $c$ là số mol trong một mét khối, $R = \const{R}$ là hằng số khí và $T$ là nhiệt độ. Định luật đếm số hạt và không hỏi chúng nặng bao nhiêu. Một phân tử lớn đẩy mạnh bằng một phân tử nhỏ.

Vậy hãy cân một ít protein, hoà tan nó và đo áp suất. Áp suất cho biết có bao nhiêu phân tử. Bạn đã biết khối lượng, và bạn chia khối lượng cho số ấy.

::: example ex:m1-01-osmotic-mass (Từ áp suất đến khối lượng, với các con số tự đặt ra)
Một dung dịch chứa \qty{10}{g} protein trong mỗi lít, ở \qty{0}{°C}. Áp suất thẩm thấu của nó là \qty{339}{Pa}. Khối lượng mol là bao nhiêu?

Trước hết tìm số mol:
$$ c = \frac{\Pi}{R\,T} = \frac{\qty{339}{Pa}}{\const{R} \times \qty{273.15}{K}} = \qty{0.149}{mol/m^3}. $$
Một mét khối dung dịch chứa \qty{10000}{g} protein. Vậy
$$ M = \frac{\qty{10000}{g/m^3}}{\qty{0.149}{mol/m^3}} = \qty{67000}{g/mol}. $$

Áp suất này lớn đến đâu? Một cột nước cao \qty{1}{cm} ép xuống với \qty{98}{Pa}. Vậy dung dịch sẽ dâng lên $339/98 = 3.5$ xentimét. Nếu phân tử nhẹ hơn bốn lần, số phân tử sẽ nhiều gấp bốn, và cột nước sẽ cao 14 xentimét. Bạn có thể phân biệt hai trường hợp bằng một cây thước.
:::

::: evidence ev:m1-01-adair (Một phân tử haemoglobin có bao nhiêu nguyên tử sắt?)
*Câu hỏi.* Khối lượng mol của haemoglobin là 16 700, hay gấp hai, ba hoặc bốn lần số ấy?

*Phương pháp.* Gilbert Adair đo trực tiếp áp suất thẩm thấu của các dung dịch haemoglobin, ở \qty{0}{°C}, và cẩn thận giữ cho protein nguyên vẹn [@adair1925].

*Đối chứng.* Sắt là phép kiểm tra. Nó được cân theo một cách khác và do những người khác. Nó chỉ cho phép các bội số nguyên của 16 700. Một phương pháp có sai số lớn không có lí do gì để rơi trúng một bội số.

*Kết quả.* Áp suất cho khối lượng khoảng \qty{67000}{g/mol} [@lavrinenko2025]. Chia cho 16 700 được 4,0. Vậy có bốn nguyên tử sắt trong một phân tử.

*Loại trừ.* Rằng phân tử chỉ có một nguyên tử sắt, cách hiểu phổ biến khi ấy. Nếu thế áp suất đã cao gấp bốn lần.

*Còn bỏ ngỏ.* Áp suất thẩm thấu cho một giá trị trung bình. Nếu một phần các phân tử đã tách thành hai nửa, khối lượng trung bình sẽ ra quá thấp, và một phép đo như thế sẽ không cho thấy điều đó.
:::

Một năm sau, phép kiểm tra thứ hai đến từ Thuỵ Điển. The Svedberg và Robin Fåhraeus quay một dung dịch haemoglobin trong một máy li tâm nhanh cho đến khi các phân tử xếp thành một độ dốc nồng độ ổn định [@svedberg1926]. Độ dốc ấy dốc đến đâu là do khối lượng của một phân tử. Câu trả lời lại là khoảng bốn lần khối lượng đi cùng một nguyên tử sắt. Hai phương pháp có điểm yếu khác nhau đã khớp với nhau, và điều này đáng giá hơn một phương pháp làm hai lần.

## Vì sao một khối lượng là tin mới

Hãy nghĩ xem một câu trả lời ổn định có nghĩa gì. Giả sử một protein là một đống lỏng lẻo gồm nhiều phân tử nhỏ, như một giọt keo. Một đống thì không có khối lượng mol: cân mười giọt keo, bạn được mười câu trả lời. Haemoglobin cho một câu trả lời, từ hai phương pháp. Một protein là một phân tử theo đúng nghĩa chặt chẽ như đường, với một công thức. Nó chỉ lớn hơn nhiều.

Ngày nay khối lượng suy ra từ trình tự. Cộng các gốc của hai chuỗi alpha và hai chuỗi beta, rồi bốn nhóm haem:
$$ 2 \times 15126 + 2 \times 15867 + 4 \times 616.5 = 64452. $$
Vậy khối lượng mol là \qty{64450}{g/mol}. Adair cao hơn số ấy 4 phần trăm, với một tấm màng, một căn phòng lạnh và một cây thước để đo áp suất.

Bạn sẽ gặp các chữ kDa trong bài báo và trên bao bì của phòng thí nghiệm. Một dalton là khối lượng của một hạt có \qty{1}{g/mol}, và một kilodalton, kDa, là một nghìn dalton. Haemoglobin có 64,5 kDa.

::: check chk:m1-01-half-the-iron
Một protein màu đỏ do ta đặt ra chứa 0,17 phần trăm sắt. Khối lượng mol nhỏ nhất có thể có của nó là bao nhiêu? Nó có khối lượng nào nếu áp suất thẩm thấu cho thấy hai nguyên tử sắt trong một phân tử?
:::
