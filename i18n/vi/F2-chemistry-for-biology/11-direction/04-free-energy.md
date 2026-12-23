---
title: Năng lượng tự do
source: content/F2-chemistry-for-biology/11-direction/04-free-energy.md
source_hash: dadaa13f
translator: agent:f2-ch11
reviewed_by: ""
---

Định luật hai quyết định chiều hướng, nhưng nó buộc bạn phải theo dõi hai biến thiên entropy cùng một lúc: của hệ và của môi trường. Với một phản ứng trong bình thì điều này vụng về. Bạn sẽ muốn chỉ nhìn vào riêng hệ, nơi phản ứng xảy ra, và đọc chiều hướng từ đó. Josiah Willard Gibbs đã tìm ra cách, trong một hồi ký dài công bố từ năm 1875 đến 1878 [@gibbs1878]. Mẹo của ông là gập entropy của môi trường trở lại vào một đại lượng thuộc về hệ.

Hãy bắt đầu từ định luật hai và entropy của môi trường ở @sec:the-second-law. Với một thay đổi tự diễn biến ở nhiệt độ và áp suất không đổi,

$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{system} - \frac{\Delta H}{T} > 0. $$

Nhân cả hai vế với $-T$, một số dương, điều này đảo chiều bất đẳng thức:

$$ -T\,\Delta S_\mathrm{total} = \Delta H - T\,\Delta S_\mathrm{system} < 0. $$

Đại lượng ở vế trái được đặt một cái tên và một ký hiệu. Nó chỉ dựng nên từ biến thiên enthalpy và biến thiên entropy của riêng hệ, không nhắc gì đến môi trường.

::: definition def:f2-11-gibbs-free-energy (Năng lượng tự do Gibbs) {lean="none: a term of chemistry, not a statement of mathematics"}
**Năng lượng tự do Gibbs** của một hệ là $G = H - TS$, dựng từ enthalpy $H$, nhiệt độ $T$ và entropy $S$ của nó. Với một phản ứng ở nhiệt độ và áp suất không đổi, biến thiên của nó là
$$ \Delta G = \Delta H - T\,\Delta S, $$
trong đó $\Delta H$ là [[enthalpy|biến thiên enthalpy]] và $\Delta S$ là [[entropy|biến thiên entropy]] của hệ. Vì $\Delta G = -T\,\Delta S_\mathrm{total}$, dấu của $\Delta G$ ngược với dấu của tổng biến thiên entropy. Một phản ứng tự diễn biến khi $\Delta G$ âm, ở thế cân bằng khi $\Delta G$ bằng không, và không tự diễn biến khi $\Delta G$ dương. Năng lượng tự do là một năng lượng, đo bằng kJ/mol.
:::

Một đại lượng này mang trọn định luật hai dưới một dạng mà bạn đọc được ngay trên hệ. Khi $\Delta G$ âm, tổng entropy của thế giới tăng, và phản ứng tự chạy về phía trước. Khi $\Delta G$ dương, phản ứng tự chạy về phía sau, và phản ứng thuận cần được giúp. Khi $\Delta G$ bằng không, phản ứng cân bằng, sẵn ở thế không đi về bên nào: đó là trạng thái [[chemical-equilibrium>]], chủ đề của Chương 13. Một $\Delta G$ âm được gọi là toả năng (exergonic), một $\Delta G$ dương là thu năng (endergonic), cặp song sinh về năng lượng tự do của toả nhiệt và thu nhiệt.

## Hai số hạng kéo ngược nhau

Hãy nhìn hai số hạng của $\Delta G = \Delta H - T\,\Delta S$. Số hạng enthalpy ưu ái một phản ứng toả nhiệt, với $\Delta H$ âm. Số hạng entropy ưu ái một phản ứng làm tăng entropy của hệ, với $\Delta S$ dương, và sức kéo của nó lớn dần theo nhiệt độ $T$. Chiều hướng phụ thuộc vào số hạng nào thắng, và điều đó có thể phụ thuộc vào nhiệt độ. @fig:f2-11-sign-chart trình bày bốn trường hợp.

::: figure fig:f2-11-sign-chart {fig=f2-11-sign-chart width=0.85 alt="Một bảng hai nhân hai. Các cột là delta H âm, nhiệt ra, và delta H dương, nhiệt vào. Các hàng là delta S dương, entropy tăng, và delta S âm, entropy giảm. Ô trên bên trái, delta H âm và delta S dương, ghi tự diễn biến ở mọi nhiệt độ. Ô dưới bên phải, delta H dương và delta S âm, ghi không tự diễn biến ở nhiệt độ nào. Ô trên bên phải, delta H dương và delta S dương, ghi tự diễn biến ở nhiệt độ cao, entropy thắng. Ô dưới bên trái, delta H âm và delta S âm, ghi tự diễn biến ở nhiệt độ thấp, enthalpy thắng."}
Bốn trường hợp của $\Delta G = \Delta H - T\,\Delta S$. Nếu một phản ứng toả nhiệt và làm tăng entropy, $\Delta G$ âm ở mọi nhiệt độ, và nó luôn chạy. Nếu nó thu nhiệt và làm giảm entropy, nó không bao giờ chạy. Ở hai trường hợp hỗn hợp, nhiệt độ quyết định: nhiệt độ cao để số hạng entropy thắng, nhiệt độ thấp để số hạng enthalpy thắng.
:::

Hai trường hợp hỗn hợp là những trường hợp thú vị, vì một thay đổi nhiệt độ có thể chuyển chiều hướng. Nước cho thấy điều đó. Sự nóng chảy thu nhiệt vào, nên $\Delta H$ dương, và nó làm tăng entropy, nên $\Delta S$ dương: đó là trường hợp trên bên phải, chỉ tự diễn biến khi nhiệt độ đủ cao. Có một nhiệt độ mà ở đó $\Delta G$ đúng bằng không, và đó là điểm nóng chảy.

::: example ex:f2-11-ice (Nhiệt độ mà ở đó băng tan)
Làm tan một mol băng, $\mathrm{H_2O(s)} \rightarrow \mathrm{H_2O(l)}$, thu vào $\Delta H = \qty{6.01}{kJ/mol}$ và làm tăng entropy thêm $\Delta S = \qty{22.0}{J/(mol K)}$ [@atkins2016]. Biến thiên năng lượng tự do ở nhiệt độ $T$ là
$$ \Delta G = \Delta H - T\,\Delta S = \qty{6010}{J/mol} - T \times \qty{22.0}{J/(mol K)}. $$
Đặt $\Delta G = 0$ để tìm nhiệt độ mà ở đó sự nóng chảy ở thế không đi về bên nào:
$$ T = \frac{\qty{6010}{J/mol}}{\qty{22.0}{J/(mol K)}} = \qty{273}{K}, $$
tức là 0 độ Celsius. Trên \qty{273}{K} thì số hạng entropy thắng, $\Delta G$ âm, và băng tự tan. Dưới mức đó thì số hạng enthalpy thắng, $\Delta G$ dương đối với sự nóng chảy, nên nước tự đóng băng thay vào đó. Năng lượng tự do tiên đoán điểm nóng chảy của nước từ hai con số đo được, và nó trả lời câu hỏi tiên đoán thứ hai: nhiệt độ quyết định điểm chuyển, ở \qty{273}{K} đối với nước. @fig:f2-11-ice-melting vẽ $\Delta G$ rơi qua không khi nhiệt độ tăng.
:::

::: figure fig:f2-11-ice-melting {fig=f2-11-ice-melting width=0.8 alt="Một đồ thị với nhiệt độ theo kelvin dọc đáy và biến thiên năng lượng tự do của sự nóng chảy, delta G, dọc cạnh bên, có một đường ngang ở delta G bằng không. Một đường thẳng dốc xuống từ trên trái đến dưới phải, cắt đường không ở 273 kelvin. Về bên trái 273, nơi delta G dương, vùng được ghi băng bền, sự nóng chảy không chạy. Về bên phải, nơi delta G âm, vùng được ghi nước bền, băng tan. Điểm cắt ở 273 kelvin được ghi điểm nóng chảy, delta G bằng không."}
Biến thiên năng lượng tự do của sự tan băng theo nhiệt độ. Đường dốc xuống vì số hạng entropy $-T\,\Delta S$ lớn dần theo nhiệt độ. Nó cắt không ở \qty{273}{K}, điểm nóng chảy. Dưới nhiệt độ đó $\Delta G$ dương và băng không tan; trên nó $\Delta G$ âm và băng tự tan.
:::

Năng lượng tự do là câu trả lời mà chương này đã hướng tới. Nó gộp nhiệt của Chương 10 và entropy của @sec:counting-arrangements vào một con số duy nhất mà dấu của nó cho biết chiều hướng của bất kỳ phản ứng nào ở nhiệt độ và áp suất cố định. Nó cũng là đại lượng mà một tế bào sống phải canh chừng và, nơi dấu sai, phải trả giá để đổi. Khoản trả giá đó là chủ đề của @sec:paying-for-the-unfavourable-step.

::: check chk:f2-11-sign
Một phản ứng có $\Delta H = \qty{-40}{kJ/mol}$ và $\Delta S = \qty{+50}{J/(mol K)}$. $\Delta G$ có âm ở nhiệt độ phòng không? Phản ứng có tự diễn biến không? Hãy nói nó là trường hợp nào trong bốn trường hợp.
:::

::: check chk:f2-11-compute
Một phản ứng có $\Delta H = \qty{+30}{kJ/mol}$ và $\Delta S = \qty{+100}{J/(mol K)}$ ở \qty{300}{K}. Hãy tính $\Delta G$, và nói xem phản ứng có tự chạy ở nhiệt độ này không.
:::

::: check chk:f2-11-crossover
Một phản ứng thu nhiệt vào và làm tăng entropy. Hãy giải thích vì sao tăng nhiệt độ có thể chuyển nó từ không tự diễn biến sang tự diễn biến, dùng $\Delta G = \Delta H - T\,\Delta S$.
:::
