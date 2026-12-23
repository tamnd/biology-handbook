---
title: Các định luật khí
source: content/F2-chemistry-for-biology/09-gases/02-the-gas-laws.md
source_hash: 29a4796c
translator: agent:f2-ch09
reviewed_by: ""
---

Đặt một quả bóng bay đã thổi phồng vào ngăn đá thì nó co lại. Lấy ra thì nó phồng trở lại. Mang một túi bimbim kín lên núi thì nó căng phồng lên. Thả một bọt khí ở đáy một hồ bơi thì nó lớn dần khi dâng lên. Trong mỗi trường hợp một lượng khí cố định đổi thể tích của nó, và mỗi thay đổi theo một quy tắc đơn giản. Ba phép đo xác định một chất khí: áp suất, thể tích và nhiệt độ của nó. Cố định lượng khí, thì ba đại lượng này ràng buộc với nhau.

Robert Boyle đo mối ràng buộc đầu tiên năm 1662. Ông nhốt không khí trong đầu kín của một ống thuỷ tinh cong và rót thuỷ ngân vào đầu hở để ép lên nó. Càng ép mạnh, khối không khí bị nhốt càng nhỏ. Ông thấy rằng áp suất nhân thể tích giữ nguyên: tăng gấp đôi áp suất thì thể tích giảm một nửa [@flowers2019]. Một thế kỷ sau Jacques Charles và Joseph Gay-Lussac đo mối ràng buộc với nhiệt độ: nung một lượng khí cố định ở áp suất cố định thì thể tích của nó tăng theo bước cùng nhiệt độ tính bằng kelvin. Amedeo Avogadro thêm mảnh cuối cùng: những thể tích bằng nhau của bất kỳ chất khí nào, ở cùng áp suất và nhiệt độ, chứa cùng số phân tử.

::: experiment xp:f2-09-boyle (Boyle ép lên không khí bị nhốt)
Năm 1662 Robert Boyle nhốt một túi không khí trong cánh ngắn, kín của một ống thuỷ tinh hình chữ J. Ông rót thuỷ ngân vào cánh dài, hở, để sức nặng của thuỷ ngân ép lên không khí bị nhốt. Khi ông thêm thuỷ ngân, không khí bị nhốt co lại. Ông đọc chiều dài của túi không khí và chênh lệch mức thuỷ ngân, cho ra áp suất. Áp suất nhân thể tích của không khí giữ gần một giá trị suốt cả lần đo [@flowers2019].
:::

Ba mối ràng buộc này nhập thành một định luật. Nó đúng chính xác cho một chất khí tưởng tượng mà các phân tử không chiếm chỗ và không hút nhau, và gần đúng cho không khí thật khi tránh xa áp suất cực lớn hay nhiệt độ thấp.

::: law law:f2-09-ideal-gas (Định luật khí lý tưởng) {evidence=xp:f2-09-boyle lean="none: an empirical law of chemistry; the evidence is Boyle's measurement"}
**Định luật khí lý tưởng** nối áp suất $p$, thể tích $V$, lượng chất $n$ tính bằng [[mole>|mol]] và nhiệt độ $T$ của một chất khí trong một phương trình:
$$ pV = nRT, $$ {#eq:f2-09-ideal-gas}
trong đó $R$ là hằng số khí mol, như nhau cho mọi chất khí. Nhiệt độ tính bằng kelvin. Định luật này sai ở áp suất cực lớn, nơi các phân tử không còn cách xa nhau, và gần nhiệt độ mà chất khí hoá lỏng.
:::

Hằng số khí $R$ mang các đơn vị làm cho hai vế khớp nhau. Giá trị của nó là $R = \const{R}$. Với áp suất tính bằng pascal, thể tích bằng mét khối và nhiệt độ bằng kelvin, @eq:f2-09-ideal-gas cho ra lượng chất tính bằng mol. @fig:f2-09-gas-laws cho thấy ba mối ràng buộc mà một định luật gộp chung lại.

::: figure fig:f2-09-gas-laws {fig=f2-09-gas-laws width=0.95 alt="Ba khung nhỏ cho thấy các mối ràng buộc bên trong định luật khí lý tưởng. Khung thứ nhất, áp suất theo thể tích ở nhiệt độ cố định, một đường cong đi xuống: tăng gấp đôi áp suất thì thể tích giảm một nửa. Khung thứ hai, thể tích theo nhiệt độ tính bằng kelvin ở áp suất cố định, một đường thẳng qua gốc. Khung thứ ba, hai hộp cùng kích thước ở cùng áp suất và nhiệt độ, mỗi hộp chứa cùng số chấm dù các chấm thuộc loại khác nhau. Mỗi khung ghi đại lượng được giữ cố định."}
Ba mối ràng buộc bên trong một định luật. Trái: ở nhiệt độ cố định, áp suất nhân thể tích là hằng số, nên đường cong đi xuống (Boyle). Giữa: ở áp suất cố định, thể tích tăng theo bước cùng nhiệt độ tính bằng kelvin (Charles). Phải: những thể tích bằng nhau ở cùng áp suất và nhiệt độ chứa cùng số phân tử (Avogadro).
:::

Định luật cho phép bạn tìm bất kỳ một trong bốn đại lượng từ ba đại lượng còn lại. Một cách dùng phổ biến là tìm thể tích mà một mol khí lấp đầy.

::: example ex:f2-09-molar-volume (Thể tích của một mol khí ở thân nhiệt)
Một mol của bất kỳ chất khí nào lấp đầy xấp xỉ cùng một thể tích ở một áp suất và nhiệt độ cho trước. Từ @eq:f2-09-ideal-gas, $V = nRT/p$. Lấy một mol khí ở thân nhiệt và áp suất mực nước biển, nên $n = \qty{1}{mol}$, $T = \qty{310}{K}$ và $p = \const{atm}$. Khi đó
$$ V = \frac{nRT}{p} = \qty{0.0254}{m^3} \approx \qty{25}{L}. $$
Một mol khí ở thân nhiệt lấp đầy khoảng 25 lít, cỡ một cái xô nhỏ, bất kể là khí gì. Đó là lý do một chất khí, dù nhẹ như vậy, vẫn chiếm nhiều chỗ đến thế: các phân tử của nó cách xa nhau.
:::

Hãy để ý điều mà định luật không chứa: loại khí. Một mol oxygen và một mol nitrogen lấp đầy cùng thể tích trong cùng điều kiện, vì định luật đếm phân tử, chứ không đếm khối lượng hay kích thước của chúng. Một chất khí nặng cân nặng hơn trong cùng thể tích, nhưng nó đẩy lên thành cũng mạnh như vậy, vì áp suất đến từ việc các phân tử va bao nhiêu lần và nhanh thế nào, chứ không từ khối lượng của chúng. Đây là điều cho phép các phần sau coi một hơi thở không khí như một chất khí, rồi tách nó thành các phần.

::: check chk:f2-09-balloon-freezer
Một quả bóng bay đã buộc co lại khi bạn đặt nó vào ngăn đá và phồng lên khi bạn hâm nóng, mà không có không khí vào ra. Dùng @eq:f2-09-ideal-gas, ở áp suất và lượng chất cố định, để giải thích thay đổi về thể tích.
:::

::: check chk:f2-09-same-volume
Một mol oxygen và một mol carbon dioxide được giữ ở cùng nhiệt độ và áp suất. Một phân tử carbon dioxide nặng hơn một phân tử oxygen. Mẫu nào lấp đầy thể tích lớn hơn, hay chúng lấp đầy như nhau? Nói vì sao.
:::
